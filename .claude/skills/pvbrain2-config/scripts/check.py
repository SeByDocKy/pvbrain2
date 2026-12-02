#!/usr/bin/env python3
"""Checks what `esphome config` does not: remote packages only, package variables, UART sharing,
baud rates, Modbus addresses, UART preferences, required secrets.
Usage: check.py pvbrain2.yaml [path/to/pvbrain2-repo]
Without a repository folder, the packages cited by the file are downloaded from raw.githubusercontent.com,
or, if that host cannot be reached, taken from a temporary git clone made from github.com.
Exit code: 0 = no error, 1 = errors found, 2 = not verified (download failed)."""
import pathlib
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request

import yaml

from common import code, includes, package_info

RAW = 'https://raw.githubusercontent.com/SeByDocKy/pvbrain2'
GIT = 'https://github.com/SeByDocKy/pvbrain2'


def download(ref, path, root):
    """Fetch a package and the files it includes into root. A missing file is left missing."""
    target = (root / path).resolve()
    if root not in target.parents or target.exists():
        return
    rel = target.relative_to(root).as_posix()
    try:
        with urllib.request.urlopen(f'{RAW}/{urllib.parse.quote(ref)}/{urllib.parse.quote(rel)}', timeout=30) as reply:
            data = reply.read()
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return
        raise
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    for name in includes(code(target)):
        download(ref, (target.parent / name).resolve().relative_to(root).as_posix(), root)


def clone(ref, target):
    """Shallow clone of one branch or tag, for sandboxes that only reach github.com."""
    try:
        subprocess.run(['git', 'clone', '--quiet', '--depth', '1', f'--branch={ref}', GIT, str(target)],
                       check=True, capture_output=True, text=True, timeout=600)
    except subprocess.CalledProcessError as err:
        not_verified(' '.join(err.stderr.split()))
    except (OSError, subprocess.TimeoutExpired) as err:
        not_verified(str(err))


def not_verified(reason):
    print(f'NOT VERIFIED: cannot download from GitHub ({reason})')
    sys.exit(2)


class Loader(yaml.SafeLoader):
    pass


def tagged(loader, suffix, node):
    if suffix == 'include' and isinstance(node, yaml.MappingNode):    # local include: keep its file and vars
        return {'__include__': True, **loader.construct_mapping(node, deep=True)}
    return f'!{suffix}'


Loader.add_multi_constructor('!', tagged)

config = pathlib.Path(sys.argv[1])
conf = yaml.load(config.read_text(encoding='utf-8'), Loader)
local = pathlib.Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else None
cache = None if local else tempfile.TemporaryDirectory()
clones = {}
serial = yaml.safe_load((pathlib.Path(__file__).parent.parent / 'references/serial.yaml').read_text())
subs = conf.get('substitutions', {})
errors, warnings, entries, refs = [], [], [], {}

for key, pkg in conf.get('packages', {}).items():
    if isinstance(pkg, dict) and pkg.get('__include__') and 'file' in pkg:    # local include, e.g. device_base
        entries.append((pkg['file'], pkg.get('vars') or {}))
        refs[pkg['file']] = 'main'
        continue
    if not isinstance(pkg, dict) or 'files' not in pkg:
        errors.append(f'package {key}: local or unsupported form, use url / ref / refresh / files')
        continue
    for item in pkg['files']:
        item = {'path': item} if isinstance(item, str) else item
        entries.append((item['path'], item.get('vars') or {}))
        refs[item['path']] = str(pkg.get('ref', 'main'))


BASE = 'pvbrain2/base/device_base.yaml'
if BASE not in [path for path, _ in entries]:
    errors.append(f'{BASE} is missing: it is mandatory (my_hours, my_minute, my_second, base of the board)')
elif entries[0][0] != BASE:
    warnings.append(f'{BASE} should be the first entry of files')
for key, pkg in conf.get('packages', {}).items():
    if isinstance(pkg, dict) and str(pkg.get('url', '')).endswith('/'):
        warnings.append(f'package {key}: remove the trailing / of the url')


def source(path):
    """Local file of a package, downloaded first when no repository folder was given."""
    if local:
        return local / path
    ref = refs[path]
    base = pathlib.Path(cache.name).resolve()
    safe = re.sub(r'\W', '_', ref)
    if ref not in clones:
        root = base / f'raw_{safe}'
        try:
            download(ref, path, root)
            return root / path
        except OSError as err:
            print(f'raw.githubusercontent.com unreachable ({err}), cloning {ref} from github.com')
            clones[ref] = base / f'git_{safe}'
            clone(ref, clones[ref])
    return clones[ref] / path


files = {path: source(path) for path, _ in entries}
infos = {path: package_info(file) for path, file in files.items() if file.exists()}
shared = set(subs)
for info in infos.values():
    shared |= info[1]

secrets = set()
for path, given in entries:
    if path not in infos:
        errors.append(f'{path}: file does not exist in the repository')
        continue
    used, _, needed, _ = infos[path]
    secrets |= needed
    for v in sorted(used - shared - set(given)):
        errors.append(f'{path}: variable {v} is missing')
    for v in sorted(set(given) - used):
        warnings.append(f'{path}: variable {v} is not used by this package')

secrets_file = config.parent / 'secrets.yaml'
if secrets_file.exists():
    known = set(yaml.load(secrets_file.read_text(encoding='utf-8'), Loader) or {})
    errors += [f'secrets.yaml: {s} is missing' for s in sorted(secrets - known)]
elif secrets:
    warnings.append('secrets needed by the packages: ' + ', '.join(sorted(secrets)))


def uart_key(uart_id):
    """Substitution that sets the baud rate of a UART id."""
    m = re.fullmatch(r'uart_\$\{uart_hub_bus\}_(\d+)', str(uart_id))
    if m:
        return f'uart{m[1]}_baudrate'
    m = re.fullmatch(r'uart_esp_(\d)', str(uart_id))
    return f'uart_esp{m[1]}_baudrate' if m else None


def uart_of(variables):
    return next((v for k, v in variables.items() if k.endswith(('uart_id', 'uartid'))), None)


owners, buses = {}, {}
for path, v in entries:
    uart = uart_of(v)
    if uart is not None:
        owner = v.get('modbus_id') or path
        if uart in owners:
            errors.append(f'{uart} is used twice: {owners[uart]} and {owner}')
        owners[uart] = owner
    if 'modbus_id' in v:
        buses[v['modbus_id']] = uart

addresses, wiring = {}, {}
for path, v in entries:
    bus = next((val for k, val in v.items() if k.endswith('_modbus_id')), None)
    address = next((val for k, val in v.items() if k.endswith(('_modbus_address', 'powermeter_address'))), None)
    if bus is not None:
        if bus not in buses:
            errors.append(f'{path}: modbus bus {bus} is not declared')
        if address is not None and (bus, address) in addresses:
            errors.append(f'{path}: address {address} on {bus} already used by {addresses[bus, address]}')
        addresses[bus, address] = path
    spec = serial.get(path, {})
    uart = buses.get(bus) if bus is not None else uart_of(v)
    if uart is None or 'modbus_id' in v:
        continue
    wiring[path] = str(uart)
    if 'baud' not in spec:
        warnings.append(f'{path}: baud rate unknown ({spec.get("source", "not in serial.yaml")}), not checked')
        continue
    key = uart_key(uart)
    if key is None or key not in subs:
        warnings.append(f'{path}: baud rate of {uart} not found, not checked')
        continue
    detail = f'{spec["status"]}: {spec["source"]}'
    if str(subs[key]) != str(spec['baud']):
        report = errors if spec['status'] in ('required', 'documented') else warnings
        report.append(f'{path}: {key} is {subs[key]}, expected {spec["baud"]} ({detail})')
    elif spec['status'] == 'to_confirm':
        warnings.append(f'{path}: {spec["baud"]} baud to confirm ({spec["source"]})')

# UART preferences (see "UART assignment" in SKILL.md).
for path, uart in wiring.items():
    physical = uart.startswith('uart_esp_')
    if '/teleinfo/' in path:
        if not physical:
            errors.append(f'{path}: teleinfo does not work on a WK2168 channel, use a physical UART (uart_esp_0)')
    elif physical and 'rylr998' not in path:
        warnings.append(f'{path}: on {uart}, a WK2168 channel is preferred')
for channel, label, folders in ((0, 'Deye or Voltronic/Axpert', ('/inverter/deye/', '/inverter/voltronic/')),
                                (3, 'SRNE', ('/solar_charger/srne/',))):
    used = [uart for path, uart in wiring.items() if any(f in path for f in folders)]
    if used and f'uart_${{uart_hub_bus}}_{channel}' not in used:
        warnings.append(f'{label}: preferred on WK2168 channel {channel}, found on {", ".join(sorted(set(used)))}')

for w in warnings:
    print('WARNING', w)
for e in errors:
    print('ERROR', e)
print(f'{len(entries)} packages, {len(errors)} error(s), {len(warnings)} warning(s)')
sys.exit(1 if errors else 0)

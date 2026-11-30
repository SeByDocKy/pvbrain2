"""Reads what a PVbrain2 package needs, following its !include files."""
import pathlib
import re


def code(path):
    """Package text without comments."""
    text = path.read_text(encoding='utf-8', errors='replace')
    return '\n'.join(re.sub(r'(^|\s)#.*', '', line) for line in text.splitlines())


def package_info(path, seen=()):
    """Return (variables used, variables defined, secrets used, files included)."""
    text = code(path)
    used = set(re.findall(r'\$\{?([A-Za-z_]\w*)', text))
    block = re.search(r'^substitutions:\n((?:[ \t]+.*\n|\n)+)', text + '\n', re.M)
    own = set(re.findall(r'^\s+(\w+):', block[1], re.M)) if block else set()
    secrets = set(re.findall(r'!secret\s+(\w+)', text))
    children = set()
    for name in re.findall(r'!include\s+([\w\-./]+\.yaml)|^\s+file:\s*([\w\-./]+\.yaml)', text, re.M):
        child = (path.parent / (name[0] or name[1])).resolve()
        if child.exists() and child not in seen:
            u, o, s, c = package_info(child, (*seen, child))
            used |= u
            own |= o
            secrets |= s
            children |= c | {child}
    return used, own, secrets, children

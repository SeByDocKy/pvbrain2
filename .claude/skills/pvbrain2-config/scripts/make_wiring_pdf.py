#!/usr/bin/env python3
"""Writes the wiring sheet of a pvbrain2.yaml, in English then in French: a plan of the board and, for each UART
channel, the converter to install (or not) and where to plug the cable.

Usage: python make_wiring_pdf.py pvbrain2.yaml [output.pdf]
Needs reportlab (pip install reportlab). Channels 0-7 are the two WK2168 of the board; 8-11 exist only with the
UART extension addon (package device_wk2168_addon_spi). The plan is a schematic, not the PCB layout.
"""
import pathlib
import re
import sys

import yaml
from reportlab.graphics.shapes import Drawing, Line, Rect, String
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

if len(sys.argv) < 2:
    sys.exit(__doc__)
config = pathlib.Path(sys.argv[1])
target = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else config.with_name('pvbrain2_wiring.pdf')
here = pathlib.Path(__file__).resolve().parent.parent / 'references'


class Loader(yaml.SafeLoader):
    pass


Loader.add_multi_constructor('!', lambda loader, suffix, node: f'!{suffix}')
conf = yaml.load(config.read_text(encoding='utf-8'), Loader)
conv = yaml.safe_load((here / 'converters.yaml').read_text())
serial = yaml.safe_load((here / 'serial.yaml').read_text())
entries = []
for pkg in (conf.get('packages') or {}).values():
    if isinstance(pkg, dict):
        for item in pkg.get('files', []):
            item = {'path': item} if isinstance(item, str) else item
            entries.append((item['path'], item.get('vars') or {}))

TXT = {
 'en': dict(
  title='PVbrain2: UART converters and wiring', file='File', board='Board with 2 x WK2168 (channels 0 to 7)',
  with_addon=' and the UART extension addon (channels 8 to 11).', no_addon='. No UART extension addon in this file (no channels 8 to 11).',
  plan='Board plan', plan_note='Schematic, not the exact PCB layout. Colour = converter to install in the slot of the channel.',
  addon_plan='UART extension addon plan (channels 8 to 11, silkscreen 1 to 4)',
  slot='slot', free='free', jst='JST 4 pins', jst_pins='VCC · RX/B · TX/A · GND', rj='RJ45 (serial only)',
  steps='How to wire', step1='1. Plug the converter of the table in the slot of the channel (colour of the plan).',
  step2='2. Next to each slot (UART 0 to 11) a 4-pin jumper selects the voltage of the VCC pin: 0V, 3.3V, 5V or 12V. It must match the supply of the converter module, and in general it also lets you power the device plugged on the 4-pin JST of that channel (0V = no power). Check the voltage the device needs before connecting it: a wrong voltage can damage it.',
  step3='3. Plug the device cable on the 4-pin JST of the same channel (VCC, RX/B, TX/A, GND): for RS485 B goes on RX/B and A on TX/A. '
        'On channels 0, 3 and 7 the RJ45 socket can be used instead (e.g. Deye on channel 0).',
  nocross='Do NOT cross RX and TX: RX of the board to RX of the device, TX to TX.',
  step5='<b>5. IMPORTANT, TTL / RS232 link on the 4-pin JST (isolated RS232 converter or UART isolator): do NOT cross RX and TX between the JST of the board and the device. Wire RX to RX and TX to TX, straight. Only RS485 uses A/B.</b>',
  step4='4. Do not forget the baud rate of each channel in the substitutions (the table gives it).',
  iso_more='<b>{n} UART isolator modules are needed but the PVbrain2 provides only 4: buy {m} more.</b>',
  shop='Shopping list', conv_h='Converter', qty='Quantity', none_used='No WK2168 channel is used: nothing to install.',
  chan='Channel by channel', heads=['Ch.', 'Devices', 'Converter to install', 'Baud', 'Notes'],
  nothing='nothing to install', confirm='(to confirm)', phys='Physical ESP32 UARTs',
  check='Points to check before buying', all_doc='Every converter above is documented by the repository.',
  chk=lambda i, k, d: f'Channel {i}: {k} to confirm for {d}',
  tc='A "to confirm" converter is deduced from the protocol or the manual, not from the repository: check the port and the voltage level of your own device.',
  rem='Reminders',
  r1='Modbus RTU over RS485 is a bus: several devices at the same baud rate can share one converter with distinct addresses (e.g. several SRNE on one line), but an inverter such as the Deye is better on a dedicated converter.',
  r2='Isolated converters (RS232 for Voltronic/Axpert, ANT BMS; UART isolator for JK BMS, Victron VE.Direct and PZEM-004T v3) are one per device.',
  r3='Teleinfo / Linky does not work on a WK2168 channel: it uses a physical ESP32 UART.',
  inst_h='Install ESPHome and flash the board',
  inst0='The easiest way is the ESPHome Device Builder desktop app (Windows 10/11, macOS, Linux): download it, run the installer, nothing else to install by hand. Official page: https://esphome.io/install/ (desktop app: https://desktop.esphome.io/). With Home Assistant you can instead install the ESPHome Device Builder app from Settings, Apps.',
  inst1='1. Install the ESPHome Device Builder, start it: it opens in your web browser.',
  inst2='2. Create a new device (or open the folder of the configurations), then paste the content of pvbrain2.yaml in it.',
  inst3='3. Open the Secrets (button at the top right) and fill in: {secrets}. Other secrets may be needed by the packages: they are listed in the answer of Claude. Never share your passwords in a chat.',
  inst4='4. Plug the ESP32-S3 of the PVbrain2 to the computer with a USB cable, then click Install and choose the serial port (first flash by USB). The first compilation takes several minutes; the next flashes can be done over Wi-Fi.',
  inst5='5. Do the wiring of this sheet with the board powered off, then power it on and check the logs.',
  esp_h='Physical ESP32 UARTs (vertical column of connectors on the right edge of the board)',
  esp_note='Three 3-pin connectors "UART ESP", wired straight to the ESP32-S3 (no WK2168), TX and RX at 3.3 V. GND is the middle pin; the two outer pins are marked with their GPIO number on the board (the function of each GPIO is given in base/device_uart_esp.yaml: TX/RX as in the plan below). These connectors carry no power: supply the module (e.g. 3.3 V for the RYLR998 LoRa module) from one of the 3V3 pins located on the left of the board (a future revision of the board will have 4-pin connectors including VCC).',
  esp_cross='IMPORTANT: on the UART ESP connectors, DO cross TX and RX (unlike the 4-pin JST of the WK2168 channels): TX of the device on the RX pin of the board, RX of the device on the TX pin of the board.',
  esp_cross_short='Cross TX and RX.',
  esp_free='free', esp_dev='Device', esp_conv='Connection',
  esp_direct='Direct TTL 3.3 V, no converter on the board side.',
  i2c_h='I2C connectors (vertical column, silkscreen "I2C 0")',
  i2c_note='The I2C 0 connectors are all wired in parallel on the same bus (i2c0_bus: SDA GPIO08, SCL GPIO09, 100 kHz): plug each module on any free connector (GND, 3V3, SCL, SDA). Two modules cannot share the same I2C address.',
  i2c_cols=['Device', 'I2C address', 'Bus', 'Notes'],
  i2c_onboard='On the board, already on this bus (nothing to plug): the two SX1509 expanders (addresses 0x3E and 0x3F), for the relays, the inputs and the DC dimmers.',
  i2c_none='No I2C module in this file: the connectors are free (for example a GP8403 for an AC dimmer, a BME280 or an INA3221).',
  i2c_conflict='WARNING: the same I2C address {a} is used by different modules: {d}. Change the address of one of them.',
  i2c_many='WARNING: {n} modules for 4 connectors: use a splitter or a TCA9548A.',
  i2c_same='Outputs: {o}. The LSA plugs on the output of this module.',
  r4='Always check wiring, baud rates and addresses before flashing.',
  mixed='WARNING: devices needing different converters share this channel: split them.',
  inv='Several devices share this bus including an inverter: a dedicated RS485 converter for the inverter (e.g. the Deye) is recommended.',
  addr='Shared Modbus bus: the devices must have distinct Modbus addresses.', clip='Supplied clipped to the PVbrain2 PCB (detach them when you receive the board): the UART isolator modules (bottom edge) and the WK2168 extension board (right edge, only needed for channels 8-11).', rj_note='Use the dedicated RJ45 socket of UART{i} for this cable (it is wired to this channel).', rj_alone='Alone on its line: keep this channel for the inverter only.', rj_pins='On the RJ45, RS485 uses pin 1 = B and pin 2 = A.', rj_jump='UART0: to use its RJ45 socket, put 2 jumpers above it, 1 to 1 and 2 to 2 (this links A and B to the RJ45).', rj_deye='Deye: plug the inverter into this RJ45 socket with a straight Ethernet cable (not crossed).', deye_iso='Deye: use an isolated RS485 converter.', rj_volt='Voltronic / Axpert on UART0: plug the inverter into the RJ45 socket of UART0 with a straight Ethernet cable (not crossed) and put 3 jumpers above the socket: GND to GND, 1 to 1 and 2 to 2. Isolated RS232 converter required.', rj_bus='Several devices share this line: daisy-chain them on the same A/B pair, each with its own Modbus address.',
  names={'rs485': 'RS485 converter (bus)', 'rs232': 'Isolated RS232 converter (one per device)', 'ttl_isolated': 'UART isolator module (provided)',
         'ttl': 'none: TTL wired straight', 'none': 'none'},
  short={'rs485': 'RS485', 'rs232': 'RS232 isolated', 'ttl_isolated': 'UART isolator', 'ttl': 'TTL direct', 'none': ''},
  note='note', unknown='Not in converters.yaml: check the port of the device.'),
 'fr': dict(
  title='PVbrain2 : convertisseurs UART et câblage', file='Fichier', board='Carte avec 2 x WK2168 (canaux 0 à 7)',
  with_addon=" et la carte d'extension UART (canaux 8 à 11).", no_addon=". Pas de carte d'extension UART dans ce fichier (pas de canaux 8 à 11).",
  plan='Plan de la carte', plan_note="Schéma, pas l'implantation exacte du PCB. Couleur = convertisseur à installer dans l'emplacement du canal.",
  addon_plan="Plan de la carte d'extension UART (canaux 8 à 11, repères 1 à 4 sur la carte)",
  slot='emplacement', free='libre', jst='JST 4 broches', jst_pins='VCC · RX/B · TX/A · GND', rj='RJ45 (série uniquement)',
  steps='Comment câbler', step1="1. Enficher le convertisseur du tableau dans l'emplacement du canal (couleur du plan).",
  step2="2. À côté de chaque emplacement (UART 0 à 11), un cavalier à 4 broches choisit la tension de la broche VCC : 0V, 3,3V, 5V ou 12V. Il doit correspondre à l'alimentation du module convertisseur et, en général, il permet aussi d'alimenter l'appareil branché sur le JST 4 broches de ce canal (0V = pas d'alimentation). Vérifier la tension dont l'appareil a besoin avant de le brancher : une mauvaise tension peut l'endommager.",
  step3="3. Brancher le câble de l'appareil sur le JST 4 broches du même canal (VCC, RX/B, TX/A, GND) : en RS485, B va sur RX/B et A sur TX/A. "
        "Sur les canaux 0, 3 et 7, la prise RJ45 peut être utilisée à la place (ex. Deye sur le canal 0).",
  nocross="Ne PAS croiser RX et TX : RX de la carte sur RX de l'appareil, TX sur TX.",
  step5="<b>5. IMPORTANT, liaison TTL / RS232 sur le JST 4 broches (convertisseur RS232 isolé ou UART isolator) : ne PAS croiser RX et TX entre le JST de la carte et l'appareil. Brancher RX sur RX et TX sur TX, en direct. Seul le RS485 utilise A/B.</b>",
  step4='4. Ne pas oublier le débit de chaque canal dans les substitutions (le tableau le donne).',
  iso_more="<b>{n} modules UART isolator sont nécessaires mais le PVbrain2 n'en fournit que 4 : en acheter {m} de plus.</b>",
  shop="Liste d'achat", conv_h='Convertisseur', qty='Quantité', none_used="Aucun canal WK2168 n'est utilisé : rien à installer.",
  chan='Canal par canal', heads=['Can.', 'Appareils', 'Convertisseur à installer', 'Débit', 'Notes'],
  nothing='rien à installer', confirm='(à confirmer)', phys='UART physiques de l\'ESP32',
  check='Points à vérifier avant achat', all_doc='Tous les convertisseurs ci-dessus sont documentés par le dépôt.',
  chk=lambda i, k, d: f'Canal {i} : {k} à confirmer pour {d}',
  tc='Un convertisseur « à confirmer » est déduit du protocole ou de la notice, pas du dépôt : vérifier le port et le niveau de tension de votre appareil.',
  rem='Rappels',
  r1="Le Modbus RTU sur RS485 est un bus : plusieurs appareils au même débit peuvent partager un convertisseur avec des adresses différentes (ex. plusieurs SRNE sur une ligne), mais un onduleur comme le Deye est mieux sur un convertisseur dédié.",
  r2="Les convertisseurs isolés (RS232 pour Voltronic/Axpert, ANT BMS ; UART isolator pour JK BMS, Victron VE.Direct et PZEM-004T v3) sont un par appareil.",
  r3="La téléinfo / Linky ne fonctionne pas sur un canal WK2168 : elle utilise un UART physique de l'ESP32.",
  inst_h='Installer ESPHome et flasher la carte',
  inst0="Le plus simple est l'application de bureau ESPHome Device Builder (Windows 10/11, macOS, Linux) : la télécharger, lancer l'installeur, rien d'autre à installer à la main. Page officielle : https://esphome.io/install/ (application de bureau : https://desktop.esphome.io/). Avec Home Assistant, on peut plutôt installer l'application ESPHome Device Builder depuis Paramètres, Applications.",
  inst1="1. Installer ESPHome Device Builder et le lancer : il s'ouvre dans votre navigateur web.",
  inst2='2. Créer un nouvel appareil (ou ouvrir le dossier des configurations), puis y coller le contenu de pvbrain2.yaml.',
  inst3="3. Ouvrir les Secrets (bouton en haut à droite) et renseigner : {secrets}. D'autres secrets peuvent être demandés par les packages : ils sont listés dans la réponse de Claude. Ne communiquez jamais vos mots de passe dans un chat.",
  inst4="4. Brancher l'ESP32-S3 du PVbrain2 à l'ordinateur avec un câble USB, puis cliquer sur Installer et choisir le port série (premier flash par USB). La première compilation prend plusieurs minutes ; les flashs suivants peuvent se faire en Wi-Fi.",
  inst5='5. Faire le câblage de cette fiche carte hors tension, puis la mettre sous tension et vérifier les logs.',
  esp_h="UART physiques de l'ESP32 (colonne verticale de connecteurs sur le bord droit de la carte)",
  esp_note="Trois connecteurs 3 broches « UART ESP », reliés directement à l'ESP32-S3 (sans WK2168), TX et RX en 3,3 V. Le GND est la broche du milieu ; les deux broches extérieures portent le numéro de GPIO sérigraphié sur la carte (la fonction de chaque GPIO est donnée dans base/device_uart_esp.yaml : TX/RX comme sur le plan ci-dessous). Ces connecteurs n'apportent pas l'alimentation : alimenter le module (par exemple en 3,3 V pour le module LoRa RYLR998) depuis l'une des broches 3V3 situées à gauche de la carte (une future évolution de la carte aura des connecteurs 4 broches incluant le VCC).",
  esp_cross="IMPORTANT : sur les connecteurs UART ESP, il FAUT croiser TX et RX (contrairement au JST 4 broches des canaux WK2168) : TX de l'appareil sur la broche RX de la carte, RX de l'appareil sur la broche TX de la carte.",
  esp_cross_short='Croiser TX et RX.',
  esp_free='libre', esp_dev='Appareil', esp_conv='Liaison',
  esp_direct='TTL 3,3 V direct, pas de convertisseur côté carte.',
  i2c_h='Connecteurs I2C (colonne verticale, sérigraphie « I2C 0 »)',
  i2c_note="Les connecteurs I2C 0 sont tous câblés en parallèle sur le même bus (i2c0_bus : SDA GPIO08, SCL GPIO09, 100 kHz) : brancher chaque module sur n'importe quel connecteur libre (GND, 3V3, SCL, SDA). Deux modules ne peuvent pas avoir la même adresse I2C.",
  i2c_cols=['Appareil', 'Adresse I2C', 'Bus', 'Notes'],
  i2c_onboard="Sur la carte, déjà sur ce bus (rien à brancher) : les deux expandeurs SX1509 (adresses 0x3E et 0x3F), pour les relais, les entrées et les variateurs DC.",
  i2c_none="Aucun module I2C dans ce fichier : les connecteurs sont libres (par exemple un GP8403 pour un variateur AC, un BME280 ou un INA3221).",
  i2c_conflict="ATTENTION : la même adresse I2C {a} est utilisée par des modules différents : {d}. Changer l'adresse de l'un d'eux.",
  i2c_many="ATTENTION : {n} modules pour 4 connecteurs : utiliser un répartiteur ou un TCA9548A.",
  i2c_same="Sorties : {o}. Le LSA se branche sur la sortie de ce module.",
  r4='Toujours vérifier le câblage, les débits et les adresses avant de flasher.',
  mixed='ATTENTION : des appareils demandant des convertisseurs différents partagent ce canal : les séparer.',
  inv="Plusieurs appareils partagent ce bus dont un onduleur : un convertisseur RS485 dédié à l'onduleur (ex. le Deye) est recommandé.",
  addr='Bus Modbus partagé : les appareils doivent avoir des adresses Modbus différentes.', clip="Fournis clipsés au PCB PVbrain2 (à détacher à la réception de la carte) : les modules UART isolator (bord bas) et la carte d'extension WK2168 (bord droit, utile seulement pour les canaux 8 à 11).", rj_note='Utiliser la prise RJ45 dédiée de l\'UART{i} pour ce câble (elle est reliée à ce canal).', rj_pins='Sur le RJ45, le RS485 utilise la broche 1 = B et la broche 2 = A.', rj_jump="UART0 : pour utiliser sa prise RJ45, mettre 2 jumpers au-dessus, 1 sur 1 et 2 sur 2 (cela relie A et B au RJ45).", rj_deye='Deye : brancher l\'onduleur sur cette prise RJ45 avec un câble Ethernet droit (non croisé).', deye_iso='Deye : utiliser un convertisseur RS485 isolé.', rj_volt="Voltronic / Axpert sur l'UART0 : brancher l'onduleur sur la prise RJ45 de l'UART0 avec un câble Ethernet droit (non croisé) et mettre 3 jumpers au-dessus de la prise : GND sur GND, 1 sur 1 et 2 sur 2. Convertisseur RS232 isolé nécessaire.", rj_alone='Seul sur sa ligne : réserver ce canal à l\'onduleur.', rj_bus='Plusieurs appareils partagent cette ligne : les chaîner sur la même paire A/B, chacun avec sa propre adresse Modbus.',
  names={'rs485': 'Convertisseur RS485 (bus)', 'rs232': 'Convertisseur RS232 isolé (un par appareil)', 'ttl_isolated': 'Module UART isolator (fourni)',
         'ttl': 'aucun : TTL en direct', 'none': 'aucun'},
  short={'rs485': 'RS485', 'rs232': 'RS232 isolé', 'ttl_isolated': 'UART isolator', 'ttl': 'TTL direct', 'none': ''},
  note='note_fr', unknown="Absent de converters.yaml : vérifier le port de l'appareil."),
}
FILL = {'rs485': '#dbeafe', 'rs232': '#fde7c8', 'ttl_isolated': '#dcfce7', 'ttl': '#f1f5f9', 'none': '#f8fafc'}


def name_of(path, v):
    return next((val for k, val in v.items() if k.endswith('_name')), None) or pathlib.Path(path).stem.removeprefix('device_')


def label(path, v):
    addr = next((val for k, val in v.items() if k.endswith('modbus_address')), None)
    return f"{name_of(path, v)} ({pathlib.Path(path).stem.removeprefix('device_')})" + (f' · Modbus @{addr}' if addr else '')


def channel(uart):
    uart = str(uart)
    m = re.fullmatch(r'uart_\$\{uart_hub_bus\}_(\d+)', uart) or re.fullmatch(r'uart_(?:spi|i2c)_(\d+)', uart)
    if m:
        return ('wk', int(m[1]))
    m = re.fullmatch(r'uart_esp_(\d)', uart)
    return ('esp', int(m[1])) if m else (None, uart)


buses = {v['modbus_id']: v.get('modbus_uart_id') for p, v in entries if 'modbus_id' in v}
used = {}
for path, v in entries:
    if 'modbus_id' in v:
        continue
    bus = next((val for k, val in v.items() if k.endswith('_modbus_id')), None)
    uart = buses.get(bus) if bus else next((val for k, val in v.items() if k.endswith(('uart_id', 'uartid'))), None)
    if uart is not None:
        used.setdefault(channel(uart), []).append((path, v))
addon = any('uart_extender_addon' in p for p, _ in entries) or any(k[0] == 'wk' and k[1] >= 8 for k in used)
count = 12 if addon else 8


def decide(items, t):
    """Converter, status, notes and baud rates of a channel."""
    kinds, notes, status, bauds = [], [], 'documented', set()
    for path, v in items:
        c = conv.get(path, {'converter': 'rs485', 'status': 'to_confirm', 'note': t['unknown'], 'note_fr': t['unknown']})
        kinds.append(c['converter'])
        status = 'documented' if c['status'] == 'documented' and status == 'documented' else 'to_confirm'
        notes.append(c.get(t['note'], c['note']))
        if 'baud' in serial.get(path, {}):
            bauds.add(str(serial[path]['baud']))
    kind = kinds[0]
    if len(set(kinds)) > 1:
        notes.insert(0, t['mixed'])
        status = 'to_confirm'
    if kind == 'rs485' and len(items) > 1:
        if any('/inverter/' in p for p, _ in items):
            notes.append(t['inv'])
            status = 'to_confirm'
        notes.append(t['addr'])
    return kind, status, list(dict.fromkeys(notes)), bauds


ss = getSampleStyleSheet()
base, bold = 'Helvetica', 'Helvetica-Bold'
try:
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    fonts = pathlib.Path('/usr/share/fonts/truetype/dejavu')
    pdfmetrics.registerFont(TTFont('DejaVu', str(fonts / 'DejaVuSans.ttf')))
    pdfmetrics.registerFont(TTFont('DejaVu-Bold', str(fonts / 'DejaVuSans-Bold.ttf')))
    base, bold = 'DejaVu', 'DejaVu-Bold'
except Exception:
    pass
body = ParagraphStyle('b', parent=ss['BodyText'], fontName=base, fontSize=8.5, leading=11)
small = ParagraphStyle('s', parent=body, fontSize=7.5, leading=9.5)
h1 = ParagraphStyle('h1', parent=ss['Title'], fontName=bold, fontSize=17)
h2 = ParagraphStyle('h2', parent=ss['Heading2'], fontName=bold, fontSize=12, spaceBefore=8, keepWithNext=1)
esc = lambda s: str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
P = lambda s, st=body: Paragraph(s, st)


def plan(t, channels, title, rj45):
    """Schematic of the slots (colour = converter), their 4-pin JST and the RJ45 sockets."""
    cols = 4
    w, h = 520, 30 + 122 * ((len(channels) + cols - 1) // cols) + (14 if rj45 else 0)
    d = Drawing(w, h)
    d.add(Rect(0, 0, w, h, rx=8, ry=8, fillColor=colors.HexColor('#eef2f7'), strokeColor=colors.HexColor('#64748b')))
    d.add(String(10, h - 16, title, fontName=bold, fontSize=9))
    for n, i in enumerate(channels):
        row, col = divmod(n, cols)
        x, y = 12 + col * 125, h - 34 - 122 * row - 100
        items = used.get(('wk', i), [])
        kind = decide(items, t)[0] if items else None
        d.add(Rect(x, y + 30, 112, 70, rx=4, ry=4, fillColor=colors.HexColor(FILL[kind] if kind else '#ffffff'),
                   strokeColor=colors.HexColor('#334155')))
        d.add(String(x + 5, y + 88, f'UART {i}', fontName=bold, fontSize=9))
        d.add(String(x + 5, y + 76, f'({t["slot"]})', fontName=base, fontSize=6.5, fillColor=colors.HexColor('#64748b')))
        if items:
            d.add(String(x + 5, y + 62, t['short'][kind] or t['names'][kind], fontName=bold, fontSize=7.5))
            for j, (p, v) in enumerate(items[:3]):
                d.add(String(x + 5, y + 50 - 9 * j, name_of(p, v)[:22], fontName=base, fontSize=7))
        else:
            d.add(String(x + 5, y + 55, t['free'], fontName=base, fontSize=8, fillColor=colors.HexColor('#94a3b8')))
        d.add(Line(x + 56, y + 30, x + 56, y + 20, strokeColor=colors.HexColor('#334155')))
        for k, pin in enumerate(('VCC', 'RX/B', 'TX/A', 'GND')):
            d.add(Rect(x + 6 + k * 26, y + 4, 24, 16, fillColor=colors.HexColor('#fde68a' if items else '#e5e7eb'),
                       strokeColor=colors.HexColor('#334155')))
            d.add(String(x + 9 + k * 26, y + 9, pin, fontName=base, fontSize=6))
        d.add(String(x + 6, y - 6, f'{t["jst"]} {i}', fontName=base, fontSize=6.5))
        if rj45 and i in (0, 3, 7):
            d.add(Rect(x + 78, y + 100, 34, 11, fillColor=colors.HexColor('#fecaca' if items else '#fee2e2'),
                       strokeColor=colors.HexColor('#7f1d1d')))
            d.add(String(x + 80, y + 103, f'RJ45 {i}', fontName=base, fontSize=6.5))
    if rj45:
        d.add(String(10, 4, 'RJ45: ' + t['rj'].split(' (', 1)[1].rstrip(')') + ', 0 / 3 / 7', fontName=base, fontSize=7))
    return d


def column_plan(t, title, rows, pins):
    """rows: (name, text, used[, pins of this row])."""
    """Vertical column of connectors: left the device, right the connector with its pins."""
    h = 30 + 34 * len(rows)
    d = Drawing(520, h)
    d.add(Rect(0, 0, 520, h, rx=8, ry=8, fillColor=colors.HexColor('#eef2f7'), strokeColor=colors.HexColor('#64748b')))
    d.add(String(10, h - 16, title, fontName=bold, fontSize=9))
    for j, row in enumerate(rows):
        name, l1, used = row[:3]
        rpins = row[3] if len(row) > 3 else pins
        y = h - 30 - 34 * (j + 1) + 6
        d.add(Rect(10, y, 300, 28, rx=4, ry=4, fillColor=colors.HexColor('#dcfce7' if used else '#ffffff'), strokeColor=colors.HexColor('#334155')))
        d.add(String(15, y + 17, name, fontName=bold, fontSize=7.5))
        d.add(String(15, y + 6, l1[:70], fontName=base, fontSize=7))
        d.add(Line(310, y + 14, 330, y + 14, strokeColor=colors.HexColor('#334155')))
        for k, pin in enumerate(rpins):
            d.add(Rect(330 + k * 46, y, 44, 28, fillColor=colors.HexColor('#fde68a' if used else '#e5e7eb'), strokeColor=colors.HexColor('#334155')))
            d.add(String(333 + k * 46, y + 10, pin, fontName=base, fontSize=6.5))
    return d


ESP_PINS = {0: ('GPIO43', 'GPIO44'), 1: ('GPIO17', 'GPIO18'), 2: ('GPIO15', 'GPIO16')}
i2c_devices = {}
for path, v in entries:
    bus = next((val for k, val in v.items() if k.endswith(('i2c_id', 'i2c_bus'))), None)
    if bus is None or 'wk2' in path:
        continue
    addr = next((str(val) for k, val in v.items() if k.endswith('address') and 'modbus' not in k), '?')
    i2c_devices.setdefault((path, addr, str(bus)), []).append(v)


I2C_MODULES = {'device_lsa_gp8403': 'GP8403', 'device_bme_280': 'BME280', 'device_bmp_280': 'BMP280', 'device_ina3221': 'INA3221'}


def i2c_module(path):
    stem = pathlib.Path(path).stem
    return I2C_MODULES.get(stem, stem.removeprefix('device_'))


def i2c_outputs(path, vs):
    """Devices driven by the outputs of a module (for example the LSA plugged on a GP8403)."""
    if 'gp8403' not in path:
        return ''
    return ', '.join(f"{name_of(path, x)} (ch.{x.get('lsa_gp8403_channel', '?')})" for x in vs)


def extra_sections(t):
    out = [P(t['esp_h'], h2), P(t['esp_note'], small), P('<b>' + esc(t['esp_cross']) + '</b>', small)]
    rows = []
    for i in range(3):
        items = used.get(('esp', i), [])
        tx, rx = ESP_PINS[i]
        rows.append((f'uart_esp_{i}  (TX {tx} / RX {rx})', ', '.join(name_of(p, v) for p, v in items) if items else t['esp_free'], bool(items),
                     (f'RX {rx[4:]}', 'GND', f'TX {tx[4:]}')))
    out += [column_plan(t, 'UART ESP', rows, ())]
    notes = [f'<b>uart_esp_{i}</b>: {esc(" ".join(decide(used[("esp", i)], t)[2]))} <b>{esc(t["esp_cross_short"])}</b>' for i in range(3) if used.get(('esp', i))]
    out += [P(n, small) for n in notes]
    out += [P(t['i2c_h'], h2), P(t['i2c_note'], small)]
    chips = sorted(i2c_devices.items(), key=lambda kv: kv[0][1])
    rows = [(f'I2C 0 - {j + 1}', i2c_module(chips[j][0][0]) + f'  ({chips[j][0][1]})' + (f'  -> {i2c_outputs(chips[j][0][0], chips[j][1])}' if i2c_outputs(chips[j][0][0], chips[j][1]) else '') if j < len(chips) else t['esp_free'], j < len(chips)) for j in range(4)]
    out += [column_plan(t, 'I2C 0', rows, ('GND', '3V3', 'SCL', 'SDA'))]
    if chips:
        data = [[P(f'<b>{c}</b>', small) for c in t['i2c_cols']]]
        for (path, addr, bus), vs in chips:
            data.append([P(esc(i2c_module(path)) + f' ({esc(pathlib.Path(path).stem.removeprefix("device_"))})', small), P(esc(addr), small), P(esc(bus), small),
                         P(esc(t['i2c_same'].format(o=i2c_outputs(path, vs))) if i2c_outputs(path, vs) else '', small)])
        tab = Table(data, colWidths=[70 * mm, 28 * mm, 28 * mm, 52 * mm])
        tab.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), 0.4, colors.grey), ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e2e8f0')), ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
        out.append(tab)
        by_addr = {}
        for (path, addr, bus), vs in chips:
            by_addr.setdefault((addr.lower(), bus), []).append(i2c_module(path))
        for (addr, bus), names in by_addr.items():
            if len(names) > 1:
                out.append(P('&#8226; ' + esc(t['i2c_conflict'].format(a=addr, d=', '.join(names))), small))
        if len(chips) > 4:
            out.append(P('&#8226; ' + esc(t['i2c_many'].format(n=len(chips))), small))
    else:
        out.append(P(t['i2c_none'], small))
    out.append(P(t['i2c_onboard'], small))
    return out


def build(lang):
    t = TXT[lang]
    out = [P(t['title'], h1),
           P(f'{t["file"]}: <b>{esc(config.name)}</b>. {t["board"]}' + (t['with_addon'] if addon else t['no_addon']), body), Spacer(1, 4)]
    rows, totals, flags = [], {}, []
    for i in range(count):
        items = used.get(('wk', i), [])
        if not items:
            rows.append((i, None))
            continue
        kind, status, notes, bauds = decide(items, t)
        if i in (0, 3, 7) and kind == 'rs485':
            notes.append(t['rj_note'].format(i=i))
            notes.append(t['rj_pins'])
            if i == 0:
                notes.append(t['rj_jump'])
            if any('/inverter/deye/' in p for p, _ in items):
                notes.append(t['rj_deye'])
            if any('/inverter/' in p for p, _ in items) and len(items) == 1:
                notes.append(t['rj_alone'])
            elif len(items) > 1:
                notes.append(t['rj_bus'])
        if kind == 'rs485' and any('/inverter/deye/' in p for p, _ in items):
            notes.append(t['deye_iso'])
        if i == 0 and kind == 'rs232' and any('/inverter/voltronic/' in p for p, _ in items):
            notes.append(t['rj_volt'])
        if kind in ('rs232', 'ttl_isolated'):
            notes.append(t['nocross'])
        totals[kind] = totals.get(kind, 0) + 1
        if status == 'to_confirm':
            flags.append(t['chk'](i, t['names'][kind], ', '.join(label(p, v) for p, v in items)))
        rows.append((i, (items, kind, status, notes, bauds)))
    out += [P(t['plan'], h2), plan(t, range(8), 'UART 0-7', True), P(t['plan_note'], small)]
    if addon:
        out += [Spacer(1, 4), plan(t, range(8, 12), t['addon_plan'], False)]
    out += [P(t['steps'], h2), P(t['step1']), P(t['step2']), P(t['step3']), P(t['step4']), P(t['step5'])]
    out.append(P(t['shop'], h2))
    out.append(P(t['clip'], small))
    if totals:
        tab = Table([[t['conv_h'], t['qty']]] + [[t['names'][k], str(n)] for k, n in sorted(totals.items())], colWidths=[100 * mm, 25 * mm])
        tab.setStyle(TableStyle([('FONTNAME', (0, 0), (-1, -1), base), ('FONTSIZE', (0, 0), (-1, -1), 8.5),
                                 ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e2e8f0')), ('GRID', (0, 0), (-1, -1), 0.4, colors.grey)]))
        out.append(tab)
        n_iso = totals.get('ttl_isolated', 0)
        if n_iso > 4:
            out += [Spacer(1, 3), P(t['iso_more'].format(n=n_iso, m=n_iso - 4))]
    else:
        out.append(P(t['none_used']))
    out.append(P(t['chan'], h2))
    data = [[P(f'<b>{x}</b>', small) for x in t['heads']]]
    styles = [('GRID', (0, 0), (-1, -1), 0.4, colors.grey), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
              ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e2e8f0'))]
    for n, (i, info) in enumerate(rows, 1):
        if info is None:
            data.append([P(str(i), small), P(f'<font color="#64748b">{t["free"]}</font>', small), P(f'<b>{t["nothing"]}</b>', small), P('', small), P('', small)])
            styles.append(('BACKGROUND', (0, n), (-1, n), colors.HexColor('#f8fafc')))
            continue
        items, kind, status, notes, bauds = info
        mark = '' if status == 'documented' else f' <font color="#b45309">{t["confirm"]}</font>'
        data.append([P(f'<b>{i}</b>', small), P('<br/>'.join(esc(label(p, v)) for p, v in items), small),
                     P(f'<b>{t["names"][kind]}</b>{mark}', small), P('/'.join(sorted(bauds)) or '?', small), P(esc(' '.join(notes)), small)])
        styles.append(('BACKGROUND', (2, n), (2, n), colors.HexColor(FILL[kind])))
    tab = Table(data, colWidths=[9 * mm, 46 * mm, 34 * mm, 17 * mm, 76 * mm], repeatRows=1)
    tab.setStyle(TableStyle(styles))
    out.append(tab)
    out += extra_sections(t)
    out.append(P(t['check'], h2))
    for text in flags or [t['all_doc']]:
        out.append(P('&#8226; ' + esc(text)))
    out += [P('&#8226; ' + t['tc']), P(t['rem'], h2)] + [P('&#8226; ' + t[k]) for k in ('r1', 'r2', 'r3', 'r4')]
    secrets = ', '.join(sorted(set(re.findall(r'!secret\s+(\w+)', '\n'.join(l for l in config.read_text().splitlines() if not l.lstrip().startswith('#')))))) or 'wifi_ssid, wifi_password, ap_password'
    out += [P(t['inst_h'], h2), P(t['inst0'])] + [P(t[k].format(secrets=secrets)) for k in ('inst1', 'inst2', 'inst3', 'inst4', 'inst5')]
    return out, len(flags)


story, nflags = build('fr')
story += [PageBreak()] + build('en')[0]
SimpleDocTemplate(str(target), pagesize=A4, leftMargin=14 * mm, rightMargin=14 * mm, topMargin=14 * mm, bottomMargin=14 * mm,
                  title='PVbrain2 wiring sheet / fiche de câblage').build(story)
print(f'{target}: {len(used)} channel(s) used, {nflags} point(s) to confirm')

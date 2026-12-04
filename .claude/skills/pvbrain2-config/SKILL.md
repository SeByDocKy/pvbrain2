---
name: pvbrain2-config
description: Generates the ESPHome file pvbrain2.yaml of the PVbrain2 project from a solar installation (inverter, BMS, shunt, meters, relays). Use to create or modify pvbrain2.yaml.
---

# Generate pvbrain2.yaml

## Rules
- Only use package paths and variables that exist in the repository. Never write register maps or entities yourself.
- **For a new file, every package is a remote package.** Never write `!include`: the user needs one file plus `secrets.yaml`.
  (A file the user already has may keep local `!include` entries, typically `device_base` and `device_debug`: keep them as they are and
  put the other modules in the remote list.)
  Use a single `pvbrain2_packages` entry: one `url` / `ref` / `refresh`, and one `files:` list with one `- path:` per
  module (plus its `vars:` if it has any). The same path may appear several times with different `vars` (3 BMS = 3 entries):
  ```yaml
  packages:
    pvbrain2_packages:
      url: https://github.com/SeByDocKy/pvbrain2
      ref: main
      refresh: 60min
      files:
        - path: pvbrain2/base/device_base.yaml
        - path: pvbrain2/bms/jikong/device_jkbms.yaml
          vars:
            bms_name: 'jkbms1'
            bms_uart_id: uart_${uart_hub_bus}_4
  ```
  This includes `device_debug`, the Modbus buses and the addon boards. No trailing `/` after the repository URL.
- `pvbrain2/base/device_base.yaml` is mandatory and always the first entry of `files:` (or the first, local `!include`, in a user's own file). It provides the base of the board
  and substitutions such as `my_hours`, `my_minute` and `my_second` (used by the BMS, shunt and meter packages): never
  redefine them in `pvbrain2.yaml`.
- A `!include` example found in comments is converted to the remote form. If its file is not in the repository, say so: it cannot be used remotely until it is pushed.
- Never write a Wi-Fi password, API key or token in the YAML, even in a comment: use `!secret`.
- `device_debug.yaml` needs the `psram:` component and `debug_psram_size`; add it only when the board's PSRAM size and mode are known.
- Leave relays, ATS, solar router and charge/discharge actions out unless the user asks for them, and then explain what they switch.
- Never invent a Modbus address, IP address or serial number: ask, or write the default and list it as "to check".

## Files to read
No clone is needed: ESPHome downloads the remote packages itself. Use the local file if you have it, otherwise read it from
`https://raw.githubusercontent.com/SeByDocKy/pvbrain2/main/<path>`:
- `.claude/skills/pvbrain2-config/references/catalogue.yaml`: packages, variables, example values, secrets.
- `.claude/skills/pvbrain2-config/references/serial.yaml`: baud rate of each serial device, with its status.
- `.claude/skills/pvbrain2-config/references/converters.yaml`: converter to install on the channel of each serial device, with its status.
- `pvbrain2.yaml`: header to copy (substitutions, `esphome:` to `wifi:`).

## RX/TX wiring rule (always state it, never mix the two cases)
| Connector on the board | RX/TX between the board and the device |
|:---|:---|
| UART 0 to 7 (and 8 to 11 with the addon board): 4-pin JST, and RJ45 sockets 0, 3, 7 | NOT crossed: RX to RX, TX to TX (straight). Only RS485 uses A/B. |
| The 3 physical UARTs `uart_esp_0..2` (3-pin connectors, column "UART ESP") | CROSSED: device TX on the board RX pin, device RX on the board TX pin. |

Say which case applies for every device in the wiring table, and repeat the rule in the PDF (it does).

**VCC supply jumper (UART 0 to 11):** next to each channel slot, a 4-pin jumper selects the voltage of the VCC pin of the 4-pin JST among 0V, 3.3V, 5V and 12V. It must match the converter module, and in general it also powers the device plugged on that JST (0V = no power). Known cases (also in `converters.yaml`): PZEM-004T v3 needs 5V; JK BMS (old and new) are already powered, so no jumper on the 4 pins (0V). For any other device, tell the user to check the voltage it needs (do not invent it). Repeat this in the PDF (it does).

## UART assignment
Preferences, for a new file. If the user gives their own file or wiring, keep it and only mention what differs.
- Prefer the WK2168 channels, `uart_${uart_hub_bus}_N` (N = 0..7; 8..11 only with the addon board), over the 3 physical
  ESP32 UARTs (`uart_esp_0..2`).
- Teleinfo / Linky: use a physical UART, for now it does not work on the WK2168. Default `uart_esp_0`
  (baud rate in `uart_esp0_baudrate`).
- LoRa RYLR998: the repository example uses a physical UART, `uart_esp_1`; keep it. The physical UART connectors are 3-pin
  (GND in the middle, the two outer pins marked with their GPIO number, see `base/device_uart_esp.yaml`) and carry no power: the module takes its
  3V3 from a 3V3 pin on the left of the board. On these connectors TX and RX are crossed (see the RX/TX wiring rule above).
- Another physical UART is acceptable only for a known exception or when no WK2168 channel is left; say why.
- Place these first, so that other devices do not take their channel:
  - Deye or Voltronic / Axpert inverter: channel 0 (`uart_${uart_hub_bus}_0`), alone on its line, plugged in the dedicated RJ45 socket of UART0, Modbus address 1. A Deye plugs straight into that socket with a straight Ethernet cable (not crossed); on the RJ45, RS485 uses pin 1 = B and pin 2 = A. To use the RJ45 of UART0, 2 jumpers must be placed above that socket, 1 to 1 and 2 to 2 (they link A and B to the RJ45); say so in the wiring table and the PDF does.
    A Voltronic / Axpert on UART0 also plugs into that RJ45 socket with a straight Ethernet cable (not crossed), with an isolated RS232 converter and 3 jumpers above the socket (GND to GND, 1 to 1, 2 to 2). With both, ask which one gets it.
  - SRNE solar charger: channel 3 (`uart_${uart_hub_bus}_3`); several SRNE share this one Modbus line with distinct addresses (RJ45 socket of UART3).
  The board has RJ45 sockets wired to channels 0, 3 and 7: on 0 (Deye) and 3 (SRNE) the inverter or charger cable plugs
  straight into the board. Say so in the wiring table. (RJ45 is only the connector here, not an Ethernet network.) Only devices with an RJ45 port use it: the old JK BMS (`device_jkbms`) has none and is wired to the 4-pin JST; the newer JK PB BMS (`device_jkpbbms`, RS485) has one and may share a Modbus bus, e.g. on the RJ45 of channel 7.
- For a Modbus device, these rules apply to the UART of its bus (`modbus_uart_id`).
- Victron: the supported products talk VE.Direct, 19200 8N1, each one on its own dedicated UART (never shared, one
  UART per unit, so two MPPT chargers take two UARTs): SmartShunt, SmartSolar MPPT chargers, Multi RS inverter.
  The repository has no MultiPlus-II package: say so instead of reusing the Multi RS one.

## I2C modules
The "I2C 0" column of connectors (pins from left to right: GND, 3V3, SCL, SDA) is one bus, `i2c0_bus` (SDA GPIO08, SCL GPIO09, 100 kHz),
shared with the two on-board SX1509 (0x3E, 0x3F). Packages take it through their `*_i2c_id` / `*_i2c_bus` variable: use `i2c0_bus`.
- Never give two different modules the same address (the catalogue gives the defaults: GP8403 0x58, BME280 0x76, BMP280 0x77, INA3221 0x40).
- A GP8403 is the I2C module; the LSA dimmers (`device_lsa_gp8403`, `lsa_gp8403_channel` 0 or 1) plug on its outputs.
- 4 connectors only: for more modules, use a splitter or a TCA9548A.

## Converters
What to install on a channel (the PDF of step 8 states it for every channel used):
- Victron VE.Direct (SmartShunt, SmartSolar, Multi RS), the old JK BMS (`device_jkbms`, UART) and PZEM-004T v3 (Modbus over TTL): TTL through the UART isolator
  module provided with the PVbrain2, one per device. The board provides only 4 of them: when the installation needs more,
  say how many to buy in the wiring table (the PDF does it too).
- Devices that also speak RS232 (Voltronic / Axpert, ANT BMS): one isolated RS232 converter per device.
- Modbus RTU over RS485: an RS485 converter. It is a bus: several devices at the same baud rate can share it with distinct
  Modbus addresses (several SRNE on one line is fine). For an inverter (e.g. the Deye) recommend a dedicated converter, and for the Deye an isolated RS485 converter.
- Anything else: see `converters.yaml`; a `to_confirm` entry is never presented as certain.

## Steps
1. Read the files above.
2. Map each device the user names to an entry of the catalogue. If the user gives their own pvbrain2.yaml, keep its names, addresses and wiring, and change only what they ask.
   A device missing from the catalogue may be newer than it: look in the repository, and say that the catalogue does not cover it.
3. If a name matches several entries (single/three phase, BMS polled or sniffed, cell count), ask one short question.
4. Give each serial device its own UART channel, following "UART assignment" above. Modbus devices may share a bus only with the same baud rate and distinct addresses.
5. Set each `uartN_baudrate` substitution to the baud rate of the device on channel N, as listed in `serial.yaml`. The repository defaults do NOT match every device.
   - `adjustable`: factory default; ask whether the user changed it on the device.
   - `to_confirm` or no `baud`: do not present a value as certain; list it as "to check".
6. Write `pvbrain2.yaml`: header copied from the repository, then the packages (`device_base` first).
   List every secret the chosen packages need.
7. Verify, if you can run code and reach GitHub: `python scripts/check.py pvbrain2.yaml` (it fetches the cited packages itself;
   add a repository folder as second argument to check a local copy). Then `esphome config pvbrain2.yaml` with a dummy
   `secrets.yaml`, if ESPHome is available. Fix and repeat until they pass.
   Without the skill folder, get it with `git clone --depth 1 https://github.com/SeByDocKy/pvbrain2` and run
   `.claude/skills/pvbrain2-config/scripts/check.py`. Exit code 2 means nothing was verified.
8. Also produce the wiring sheet `pvbrain2_wiring.pdf` with `python scripts/make_wiring_pdf.py pvbrain2.yaml` (needs reportlab,
   `pip install reportlab`). It is a required deliverable: always produce it and give it to the user, unless they say they do not want it.
   It is in French then in English and contains:
   - the converter to install (RS485, RS232, UART isolator, none) on each channel `uart_${uart_hub_bus}_0` to `_7` (`_8` to `_11` only if the file
     has the `device_wk2168_addon_spi.yaml` package), with a plan of the board (slot, 4-pin JST and RJ45 of each channel) and a shopping list;
   - the 3 physical ESP32 UART connectors (column "UART ESP", right edge): 3 pins, GND in the middle, outer pins marked with their GPIO number
     (functions in `base/device_uart_esp.yaml`), no power on them (a RYLR998 takes its 3V3 from a 3V3 pin on the left of the board); here TX and RX ARE crossed (device TX on the board RX pin, device RX on the board TX pin), unlike the 4-pin JST of the WK2168 channels;
   - the I2C connectors (column "I2C 0", GND, 3V3, SCL, SDA): each module with its address (a GP8403 is shown as the module, with the LSA on its
     outputs), address conflicts, and the SX1509 on board;
   - the warning, in a step and in the notes of each RS232 / UART isolator channel, that on the 4-pin JST of a TTL or RS232 link RX and TX are
     NOT crossed (RX to RX, TX to TX, straight; only RS485 uses A/B);
   - a section on how to install ESPHome (Device Builder desktop app, https://esphome.io/install/) and flash the board.
   Take the converters from `converters.yaml`; a `to_confirm` converter is shown as to confirm, never as certain.
   Without code execution, give the same tables in the answer: channel, devices, converter, baud rate.
9. Answer with the file, the PDF, the list of the `!secret` names the user must define (the PDF refers to it; `check.py` prints it), a wiring table (device, UART channel, baud rate, address), the points to check, and what was not
   verified (checks not run, no compilation, no test on hardware).

## Converting an existing file
A `pvbrain2.yaml` with one package key per device (old form) is converted with `python scripts/convert_packages.py old.yaml > pvbrain2.yaml`.
It keeps the header, the active entries in their order and the local `!include` entries (`device_base`, `device_debug`), turns every other module into a
`- path:` of one `pvbrain2_packages` entry, keeps the commented options in the new form and drops the commented copies of active entries.
Then compare `esphome config` of the two files (same output expected, apart from the source paths) and run `check.py`.

## Maintenance (repository maintainers only)
Not part of generating a file. After adding or changing a package:
1. For a serial device, add or update its entry in `references/serial.yaml`, with its source, and in `references/converters.yaml` (converter and status).
2. Run `python scripts/build_catalogue.py <repo> [pvbrain2.yaml with more examples]` and commit `references/catalogue.yaml`.
   The second argument only adds example values; without it, examples from an earlier run with it are dropped.

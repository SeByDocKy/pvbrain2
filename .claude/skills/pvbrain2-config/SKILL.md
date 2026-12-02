---
name: pvbrain2-config
description: Generates the ESPHome file pvbrain2.yaml of the PVbrain2 project from a solar installation (inverter, BMS, shunt, meters, relays). Use to create or modify pvbrain2.yaml.
---

# Generate pvbrain2.yaml

## Rules
- Only use package paths and variables that exist in the repository. Never write register maps or entities yourself.
- **Every package is a remote package.** Never write `!include`: the user needs one file plus `secrets.yaml`.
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
- `pvbrain2/base/device_base.yaml` is mandatory and always the first entry of `files:`. It provides the base of the board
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

## UART assignment
Preferences, for a new file. If the user gives their own file or wiring, keep it and only mention what differs.
- Prefer the WK2168 channels, `uart_${uart_hub_bus}_N` (N = 0..7; 8..11 only with the addon board), over the 3 physical
  ESP32 UARTs (`uart_esp_0..2`).
- Teleinfo / Linky: use a physical UART, for now it does not work on the WK2168. Default `uart_esp_0`
  (baud rate in `uart_esp0_baudrate`).
- LoRa RYLR998: the repository example uses a physical UART, `uart_esp_1`; keep it.
- Another physical UART is acceptable only for a known exception or when no WK2168 channel is left; say why.
- Place these first, so that other devices do not take their channel:
  - Deye or Voltronic / Axpert inverter: channel 0 (`uart_${uart_hub_bus}_0`), alone on its line, plugged in the dedicated RJ45 socket of UART0, Modbus address 1. With both, ask which one gets it.
  - SRNE solar charger: channel 3 (`uart_${uart_hub_bus}_3`); several SRNE share this one Modbus line with distinct addresses (RJ45 socket of UART3).
  The board has RJ45 sockets wired to channels 0, 3 and 7: on 0 (Deye) and 3 (SRNE) the inverter or charger cable plugs
  straight into the board. Say so in the wiring table. (RJ45 is only the connector here, not an Ethernet network.) Only devices with an RJ45 port use it: the old JK BMS (`device_jkbms`) has none and is wired to the 4-pin JST; the newer JK PB BMS (`device_jkpbbms`, RS485) has one and may share a Modbus bus, e.g. on the RJ45 of channel 7.
- For a Modbus device, these rules apply to the UART of its bus (`modbus_uart_id`).
- Victron: the supported products talk VE.Direct, 19200 8N1, each one on its own dedicated UART (never shared, one
  UART per unit, so two MPPT chargers take two UARTs): SmartShunt, SmartSolar MPPT chargers, Multi RS inverter.
  The repository has no MultiPlus-II package: say so instead of reusing the Multi RS one.

## Converters
What to install on a channel (the PDF of step 8 states it for every channel used):
- Victron VE.Direct (SmartShunt, SmartSolar, Multi RS) and PZEM-004T v3 (Modbus over TTL): TTL through the UART isolator
  module provided with the PVbrain2, one per device.
- Devices that also speak RS232 (Voltronic / Axpert, JK BMS, ANT BMS): one isolated RS232 converter per device.
- Modbus RTU over RS485: an RS485 converter. It is a bus: several devices at the same baud rate can share it with distinct
  Modbus addresses (several SRNE on one line is fine). For an inverter (e.g. the Deye) recommend a dedicated converter.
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
8. Also produce the wiring sheet `pvbrain2_wiring.pdf`: the converter to install (RS485, RS232, UART isolator, none) on each
   channel `uart_${uart_hub_bus}_0` to `_7`, and `_8` to `_11` only if the file has the `device_wk2168_addon_spi.yaml` package
   (UART extension addon), with a plan of the board (slot, 4-pin JST and RJ45 of each channel) and a shopping list. The PDF is in French then in English. It is a required deliverable: always produce it (and always give it to the user), unless the user says they do not want it. Run `python scripts/make_wiring_pdf.py pvbrain2.yaml` (needs reportlab,
   `pip install reportlab`). Without code execution, give the same table in the answer: channel, devices, converter, baud rate.
   Take the converters from `converters.yaml`; a `to_confirm` converter is shown as to confirm, never as certain.
9. Answer with the file, the PDF, a wiring table (device, UART channel, baud rate, address), the points to check, and what was not
   verified (checks not run, no compilation, no test on hardware).

## Maintenance (repository maintainers only)
Not part of generating a file. After adding or changing a package:
1. For a serial device, add or update its entry in `references/serial.yaml`, with its source, and in `references/converters.yaml` (converter and status).
2. Run `python scripts/build_catalogue.py <repo> [pvbrain2.yaml with more examples]` and commit `references/catalogue.yaml`.
   The second argument only adds example values; without it, examples from an earlier run with it are dropped.

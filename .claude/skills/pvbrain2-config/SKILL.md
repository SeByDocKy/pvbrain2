---
name: pvbrain2-config
description: Generates the ESPHome file pvbrain2.yaml of the PVbrain2 project from a solar installation (inverter, BMS, shunt, meters, relays). Use to create or modify pvbrain2.yaml.
---

# Generate pvbrain2.yaml

## Rules
- Only use package paths and variables that exist in the repository. Never write register maps or entities yourself.
- **Every package is a remote package.** Never write `!include`: the user needs one file plus `secrets.yaml`. One key per device, in this form:
  ```yaml
  packages:
    bms_1:
      url: https://github.com/SeByDocKy/pvbrain2/
      ref: main
      refresh: 0s
      files:
        - path: 'pvbrain2/bms/jikong/device_jkbms.yaml'
          vars:
            bms_uart_id: uart_${uart_hub_bus}_4
  ```
  This includes `device_base`, `device_debug`, the Modbus buses and the addon boards.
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
  - Deye or Voltronic / Axpert inverter: channel 0 (`uart_${uart_hub_bus}_0`). With both, ask which one gets it.
  - SRNE solar charger: channel 3 (`uart_${uart_hub_bus}_3`).
  The board has RJ45 sockets wired to channels 0, 3 and 7: on 0 (Deye) and 3 (SRNE) the inverter or charger cable plugs
  straight into the board. Say so in the wiring table. (RJ45 is only the connector here, not an Ethernet network.)
- For a Modbus device, these rules apply to the UART of its bus (`modbus_uart_id`).
- Victron: the supported products talk VE.Direct, 19200 8N1, each one on its own dedicated UART (never shared, one
  UART per unit, so two MPPT chargers take two UARTs): SmartShunt, SmartSolar MPPT chargers, Multi RS inverter.
  The repository has no MultiPlus-II package: say so instead of reusing the Multi RS one.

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
8. Answer with the file, a wiring table (device, UART channel, baud rate, address), the points to check, and what was not
   verified (checks not run, no compilation, no test on hardware).

## Maintenance (repository maintainers only)
Not part of generating a file. After adding or changing a package:
1. For a serial device, add or update its entry in `references/serial.yaml`, with its source.
2. Run `python scripts/build_catalogue.py <repo> [pvbrain2.yaml with more examples]` and commit `references/catalogue.yaml`.
   The second argument only adds example values; without it, examples from an earlier run with it are dropped.

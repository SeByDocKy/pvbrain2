---
name: pvbrain2-config
description: Generates the ESPHome file pvbrain2.yaml of the PVbrain2 project from a description of a solar installation (inverter, BMS, shunt, meters, relays). Use when someone asks to create or modify pvbrain2.yaml.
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

## Steps
1. Read the files above.
2. Map each device the user names to an entry of the catalogue. If the user gives their own pvbrain2.yaml, keep its names, addresses and wiring, and change only what they ask.
   A device missing from the catalogue may be newer than it: look in the repository, and say that the catalogue does not cover it.
3. If a name matches several entries (single/three phase, BMS polled or sniffed, cell count), ask one short question.
4. Give each serial device its own UART channel (`uart_${uart_hub_bus}_N`, N = 0..7). Modbus devices may share a bus only with the same baud rate and distinct addresses.
5. Set each `uartN_baudrate` substitution to the baud rate of the device on channel N, as listed in `serial.yaml`. The repository defaults do NOT match every device.
   - `adjustable`: factory default; ask whether the user changed it on the device.
   - `to_confirm` or no `baud`: do not present a value as certain; list it as "to check".
6. Write `pvbrain2.yaml`: header copied from the repository, then the packages (`device_base` first).
   List every secret the chosen packages need.
7. Verify, if you can run code and reach GitHub: `python scripts/check.py pvbrain2.yaml` (it downloads the cited packages;
   add a repository folder as second argument to check a local copy). Then `esphome config pvbrain2.yaml` with a dummy
   `secrets.yaml`, if ESPHome is available. Fix and repeat until they pass.
   Without the skill folder, first download `scripts/check.py`, `scripts/common.py` and `references/serial.yaml`, keeping
   this layout. Exit code 2 means nothing was verified.
8. Answer with the file, a wiring table (device, UART channel, baud rate, address), the points to check, and what was not
   verified (checks not run, no compilation, no test on hardware).

## Maintenance (repository maintainers only)
Not part of generating a file. After adding or changing a package:
1. For a serial device, add or update its entry in `references/serial.yaml`, with its source.
2. Run `python scripts/build_catalogue.py <repo> [pvbrain2.yaml with more examples]` and commit `references/catalogue.yaml`.
   The second argument only adds example values; without it, examples from an earlier run with it are dropped.

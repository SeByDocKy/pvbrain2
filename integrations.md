# Available integrations

[⬅️ Back to the README](README.md)

Every item below is a ready-made ESPHome package of the [`pvbrain2/`](pvbrain2) folder, usable as a remote package.

| Category | What you will find |
|:---|:---|
| ☀️ [Hybrid and off-grid inverters](#hybrid-and-off-grid-inverters) | Deye, Voltronic / Axpert, Growatt, Sofar, SolaX, EASUN, Victron |
| 🔌 [Micro-inverters](#micro-inverters) | Deye, Hoymiles, TSUN |
| 🔋 [AC-coupled plug and play batteries](#ac-coupled-plug-and-play-batteries) | Anker, Bluetti, EcoFlow, Hoymiles, Indevolt, Jackery, Marstek, Zendure |
| 🧠 [Battery management systems](#battery-management-systems) | JK, ANT, Daly, Seplos, Pace, Pylontech |
| 🌞 [Solar charge controllers](#solar-charge-controllers) | Victron, SRNE, eSmart3 |
| ⚡ [Power meters and shunts](#power-meters-and-shunts) | JSY, Eastron, PZEM, Sinotimer, INA3221, Victron, Junctek, Linky |
| 🚗 [EV charging](#ev-charging) | ETEK EkePC2 |
| 🔥 [Solar diversion and dimmers](#solar-diversion-and-dimmers) | Regulators, AC and DC dimmers |
| 🎛️ [Relays, inputs and heating](#relays-inputs-and-heating) | Relays, ATS, optocouplers, Fil Pilote |
| 📡 [Communication and buses](#communication-and-buses) | Modbus, CAN, LoRa, UART expanders |
| 🌡️ [Environment and comfort](#environment-and-comfort) | Temperature, pressure, irradiance, fan, lights, buzzer |
| 🤖 [Automations, calculations and services](#automations-calculations-and-services) | ATS logic, totals, statistics, PVOutput |
| 🧱 [System building blocks](#system-building-blocks) | Boards, base configuration, debug |

> [!NOTE]
> 🧪 : the component documentation says it is not (or only partly) validated on real hardware. The absence of this mark is **not** a guarantee that every model has been tested.

## Hybrid and off-grid inverters

| Brand | Models / series | Interface | Package(s) |
|:---|:---|:---|:---|
| **Deye** | Single-phase low-voltage hybrid (native component) 🧪 | Modbus RTU | [`deye_lv_mono`](pvbrain2/inverter/deye/device_deye_lv_mono.yaml) |
| **Deye** | Three-phase low-voltage hybrid (native component) 🧪 | Modbus RTU | [`deye_lv_tri`](pvbrain2/inverter/deye/device_deye_lv_tri.yaml) |
| **Deye** | Single-phase hybrid (`modbus_controller`) | Modbus RTU | [`deye`](pvbrain2/inverter/deye/device_deye.yaml) · [`deye_nominal`](pvbrain2/inverter/deye/device_deye_nominal.yaml) · [`deye_advanced`](pvbrain2/inverter/deye/device_deye_advanced.yaml) |
| **Deye** | Three-phase hybrid (`modbus_controller`) | Modbus RTU | [`deye_tri`](pvbrain2/inverter/deye/device_deye_tri.yaml) · [`deye_tri_nominal`](pvbrain2/inverter/deye/device_deye_tri_nominal.yaml) · [`deye_tri_advanced`](pvbrain2/inverter/deye/device_deye_tri_advanced.yaml) |
| **Voltronic / Axpert** | Axpert Max (two variants) | UART (RS232) | [`axpert_max`](pvbrain2/inverter/voltronic/device_axpert_max.yaml) · [`axpert_max_new`](pvbrain2/inverter/voltronic/device_axpert_max_new.yaml) |
| **Growatt** | Grid inverter, SPF off-grid series | Modbus RTU | [`growatt`](pvbrain2/inverter/growatt/device_growatt.yaml) · [`growatt_spf`](pvbrain2/inverter/growatt/device_growatt_spf.yaml) |
| **Sofar** | Generic, G3, KTL-G3 | Modbus RTU | [`sofar`](pvbrain2/inverter/sofar/device_sofar.yaml) · [`sofar_G3`](pvbrain2/inverter/sofar/device_sofar_G3.yaml) · [`sofar_KTLG3`](pvbrain2/inverter/sofar/device_sofar_KTLG3.yaml) |
| **SolaX** | X1 AC | Modbus RTU | [`solax_x1ac`](pvbrain2/inverter/solax/device_solax_x1ac.yaml) |
| **EASUN** | SMG II | Modbus RTU | [`smg2`](pvbrain2/inverter/EASUN/device_smg2.yaml) |
| **Victron** | Multi RS | VE.Direct | [`multirs`](pvbrain2/inverter/victron/device_multirs.yaml) |

<p align="right"><a href="#available-integrations">⬆️ Back to the index</a></p>

## Micro-inverters

| Brand | Models / series | Interface | Package(s) |
|:---|:---|:---|:---|
| **Deye** | GEN3 and GEN4, 2 MPPT (SUN600–1000G3, SUN-M60–100G4) and 4 MPPT (SUN1300–2000G3, SUN-M130–220G4) 🧪 | Local TCP (Wi-Fi) | [`deyemi-2t`](pvbrain2/microinverter/deye/device_deyemi-2t.yaml) · [`deyemi-4t`](pvbrain2/microinverter/deye/device_deyemi-4t.yaml) |
| **Hoymiles** | HMS-W series with built-in Wi-Fi: 1T, 2T, 4T 🧪 | Local TCP (Wi-Fi) | [`hmsw-1t`](pvbrain2/microinverter/hoymiles/device_hmsw-1t.yaml) · [`hmsw-2t`](pvbrain2/microinverter/hoymiles/device_hmsw-2t.yaml) · [`hmsw-4t`](pvbrain2/microinverter/hoymiles/device_hmsw-4t.yaml) |
| **TSUN / TSOL** | GEN3 PLUS (e.g. MX1000, MS800–MS2000): 1T, 2T, 4T | Local TCP (Wi-Fi) | [`tsungen3-1t`](pvbrain2/microinverter/tsun/device_tsungen3-1t.yaml) · [`tsungen3-2t`](pvbrain2/microinverter/tsun/device_tsungen3-2t.yaml) · [`tsungen3-4t`](pvbrain2/microinverter/tsun/device_tsungen3-4t.yaml) |

<p align="right"><a href="#available-integrations">⬆️ Back to the index</a></p>

## AC-coupled plug and play batteries

| Brand | Models / series | Interface | Package(s) |
|:---|:---|:---|:---|
| **Anker SOLIX** | Solarbank Max AC, XE AC, Max 🧪, XE 🧪, 4 E5000 Pro 🧪 | Modbus RTU / TCP | [`anker_solix`](pvbrain2/ac_coupled_batteries/anker/solix/device_anker_solix.yaml) |
| **Bluetti** | Balco 260, Balco 500 🧪 | Modbus TCP | [`bluetti_balco260`](pvbrain2/ac_coupled_batteries/bluetti/balco/device_bluetti_balco260.yaml) · [`bluetti_balco500`](pvbrain2/ac_coupled_batteries/bluetti/balco/device_bluetti_balco500.yaml) |
| **EcoFlow** | STREAM 5000, STREAM AC 5000 🧪 | Modbus TCP | [`ecoflow_stream`](pvbrain2/ac_coupled_batteries/ecoflow/stream/device_ecoflow_stream.yaml) |
| **Hoymiles** | HiBattery 4020 X 🧪 | Local MQTT (broker on the ESP32) | [`hibattery`](pvbrain2/ac_coupled_batteries/hoymiles/hibattery/device_hibattery.yaml) |
| **Indevolt** | SolidFlex / PowerFlex 2000 and 3000, SolidFlex 1200, BK1600 / Ultra 🧪 | Local HTTP | [`indevolt`](pvbrain2/ac_coupled_batteries/indevolt/flex/device_indevolt.yaml) |
| **Jackery** | SolarVault 3 | Local MQTT (broker on the ESP32) | [`jackerysv3`](pvbrain2/ac_coupled_batteries/jackery/solarvault/device_jackerysv3.yaml) |
| **Marstek** | Venus A 🧪, D 🧪, E v1/v2, E v3 🧪 | Modbus RTU / TCP | [`marstek`](pvbrain2/ac_coupled_batteries/marstek/venus/device_marstek.yaml) · [`marstek_a`](pvbrain2/ac_coupled_batteries/marstek/venus/device_marstek_a.yaml) · [`marstek_d`](pvbrain2/ac_coupled_batteries/marstek/venus/device_marstek_d.yaml) · [`marstek_e_v12`](pvbrain2/ac_coupled_batteries/marstek/venus/device_marstek_e_v12.yaml) · [`marstek_e_v3`](pvbrain2/ac_coupled_batteries/marstek/venus/device_marstek_e_v3.yaml) |
| **Zendure** | SolarFlow 800 / 800 Plus / 800 Pro / 1600 AC+ / 2400 AC / AC+ / Pro | Local HTTP (zenSDK) | [`zensdk`](pvbrain2/ac_coupled_batteries/zendure/zensdk/device_zensdk.yaml) |

<p align="right"><a href="#available-integrations">⬆️ Back to the index</a></p>

## Battery management systems

| Brand | Models / series | Interface | Package(s) |
|:---|:---|:---|:---|
| **JK (Jikong)** | JK BMS (UART) | UART | [`jkbms`](pvbrain2/bms/jikong/device_jkbms.yaml) |
| **JK (Jikong)** | JK-PB series | Modbus RTU | [`jkpbbms`](pvbrain2/bms/jikong/device_jkpbbms.yaml) · [`jkpb0116`](pvbrain2/bms/jikong/device_jkpb0116.yaml) · [`jkpb1732`](pvbrain2/bms/jikong/device_jkpb1732.yaml) |
| **JK (Jikong)** | JK-PB series, passive sniffing of the RS485 bus | RS485 sniffer | [`JK-PB_RS485_sniffer`](pvbrain2/bms/jikong/device_JK-PB_RS485_sniffer.yaml) · [`JK-PB_RS485_entities`](pvbrain2/bms/jikong/device_JK-PB_RS485_entities.yaml) |
| **ANT** | Current and old protocol | UART | [`antbms`](pvbrain2/bms/ant/device_antbms.yaml) · [`antbms_old`](pvbrain2/bms/ant/device_antbms_old.yaml) |
| **Daly** | HKMS series | Modbus RTU | [`daly_hkms_bms`](pvbrain2/bms/daly/device_daly_hkms_bms.yaml) |
| **Seplos** | V1 / V2, V3 | UART (V1/V2), Modbus RTU (V3) | [`seplosbms`](pvbrain2/bms/seplos/device_seplosbms.yaml) · [`seplosbmsv3`](pvbrain2/bms/seplos/device_seplosbmsv3.yaml) |
| **Pace** | Pace BMS | Modbus RTU | [`pacebms`](pvbrain2/bms/pace/device_pacebms.yaml) |
| **Pylontech** | Pylontech batteries (console port) | UART | [`pylontech`](pvbrain2/bms/pylontech/device_pylontech.yaml) |

<p align="right"><a href="#available-integrations">⬆️ Back to the index</a></p>

## Solar charge controllers

| Brand | Models / series | Interface | Package(s) |
|:---|:---|:---|:---|
| **Victron** | SmartSolar MPPT | VE.Direct | [`smartsolar`](pvbrain2/solar_charger/victron/device_smartsolar.yaml) |
| **SRNE** | MPPT charge controllers | Modbus RTU | [`srne`](pvbrain2/solar_charger/srne/device_srne.yaml) |
| **eSmart** | eSmart3 | UART | [`esmart3`](pvbrain2/solar_charger/esmart3/device_esmart3.yaml) |

<p align="right"><a href="#available-integrations">⬆️ Back to the index</a></p>

## Power meters and shunts

| Type | Brand / model | Interface | Package(s) |
|:---|:---|:---|:---|
| AC | **JSY** MK-1039, MK-193, MK-194, MK-3xx | Modbus RTU | [`jsy1039`](pvbrain2/powermeter/ac/jsy/device_jsy1039.yaml) · [`jsy193`](pvbrain2/powermeter/ac/jsy/device_jsy193.yaml) · [`jsy194`](pvbrain2/powermeter/ac/jsy/device_jsy194.yaml) · [`jsy3xx`](pvbrain2/powermeter/ac/jsy/device_jsy3xx.yaml) |
| AC | **Eastron** SDM series | Modbus RTU | [`sdm`](pvbrain2/powermeter/ac/eastron/device_sdm.yaml) |
| AC | **Peacefair** PZEM-004T v3 | Modbus RTU | [`pzem004tv3`](pvbrain2/powermeter/ac/peacefair/device_pzem004tv3.yaml) |
| AC | **Sinotimer** DDS6619, DTS6619 | Modbus RTU | [`dds6619`](pvbrain2/powermeter/ac/sinotimer/dds6619/device_dds6619.yaml) · [`dts6619`](pvbrain2/powermeter/ac/sinotimer/dts6619/device_dts6619.yaml) |
| AC | **Linky** (French utility meter): historic and standard modes | Teleinfo (UART) | [`historique`](pvbrain2/addons/teleinfo/historique.yaml) · [`standard`](pvbrain2/addons/teleinfo/standard.yaml) |
| AC | Current clamps (clamp meter add-on board) | I²C (ADS1115, TCA9548A) | [`clamp_meter`](pvbrain2/addons/clamp_meter/device_clamp_meter.yaml) · [`ads1115`](pvbrain2/addons/clamp_meter/device_ads1115.yaml) · [`tca9548a`](pvbrain2/addons/clamp_meter/device_tca9548a.yaml) |
| DC | **JSY** MK-231 | Modbus RTU | [`jsy231`](pvbrain2/powermeter/dc/jsy/device_jsy231.yaml) |
| DC | **Peacefair** PZEM DC | Modbus RTU | [`pzemdc`](pvbrain2/powermeter/dc/peacefair/device_pzemdc.yaml) |
| DC | **Texas Instruments** INA3221 (3 channels) | I²C | [`ina3221`](pvbrain2/powermeter/dc/texas_instruments/device_ina3221.yaml) |
| Shunt | **Victron** SmartShunt | VE.Direct | [`smartshunt`](pvbrain2/powermeter/dc/victron/device_smartshunt.yaml) |
| Shunt | **Victron** SmartShunt (YamBMS combine) | VE.Direct | [`UART`](pvbrain2/powermeter/dc/yambms/shunt_combine_Victron_SmartShunt_UART.yaml) · [`UART expander`](pvbrain2/powermeter/dc/yambms/shunt_combine_Victron_SmartShunt_UART_expander.yaml) |
| Shunt | **Victron** SmartShunt (YamBMS combine) | Bluetooth LE | [`BLE`](pvbrain2/powermeter/dc/yambms/shunt_combine_Victron_SmartShunt_BLE.yaml) · [`BLE connect`](pvbrain2/powermeter/dc/yambms/shunt_combine_Victron_SmartShunt_BLE_connect.yaml) |
| Shunt | **Junctek** KH-F (YamBMS combine) | UART | [`Junctek KH-F`](pvbrain2/powermeter/dc/yambms/shunt_combine_Junctek_KHF_UART.yaml) |

<p align="right"><a href="#available-integrations">⬆️ Back to the index</a></p>

## EV charging

| Brand | Models / series | Interface | Package(s) |
|:---|:---|:---|:---|
| **ETEK** | EkePC2 charge controller | Modbus RTU | [`ekepc2`](pvbrain2/evse/etek/device_ekepc2.yaml) |

<p align="right"><a href="#available-integrations">⬆️ Back to the index</a></p>

## Solar diversion and dimmers

| Function | Description | Interface | Package(s) |
|:---|:---|:---|:---|
| Diversion regulator | PID on the battery current (OffSR), full and basic versions | Software | [`offsr`](pvbrain2/solar_router/device_offsr.yaml) · [`offsr_basic`](pvbrain2/solar_router/device_offsr_basic.yaml) |
| Diversion regulator | Two outputs (BiOffSR) | Software | [`bioffsr`](pvbrain2/solar_router/device_bioffsr.yaml) |
| Diversion regulator | Solar PID router | Software | [`solar_router`](pvbrain2/solar_router/device_solar_router.yaml) |
| AC dimmer | RobotDyn module | GPIO (zero crossing) | [`robotdyn`](pvbrain2/dimmer/ac_dimmer/device_robotdyn.yaml) |
| AC power control | SSR / voltage regulator driven in PWM | SX1509 | [`lsa_sx1509`](pvbrain2/dimmer/ac_dimmer/device_lsa_sx1509.yaml) |
| AC power control | SSR / voltage regulator driven in 0–10 V (GP8403 / GP8413) | I²C | [`lsa_gp8403`](pvbrain2/dimmer/ac_dimmer/device_lsa_gp8403.yaml) |
| DC dimmer | D4184 MOSFET module | SX1509 | [`d4184_sx1509`](pvbrain2/dimmer/dc_dimmer/device_d4184_sx1509.yaml) |

<p align="right"><a href="#available-integrations">⬆️ Back to the index</a></p>

## Relays, inputs and heating

| Function | Description | Interface | Package(s) |
|:---|:---|:---|:---|
| Relays | Relay boards | SX1509 | [`relay`](pvbrain2/relay/device_relay.yaml) |
| Switches | 16 switches on one SX1509 | SX1509 | [`sx1509_switch_x16`](pvbrain2/template/sx1509_based/sx1509_switch_x16.yaml) |
| ATS | Automatic transfer switch | Software + relays | [`ats`](pvbrain2/ats/device_ats.yaml) |
| Inputs | Optocoupler (AC source detection) | SX1509 | [`opto`](pvbrain2/optocoupler/device_opto.yaml) |
| Inputs | Binary sensor (dry contact) | SX1509 | [`binary_sensor`](pvbrain2/binary_sensor/device_binary_sensor.yaml) |
| Inputs | Programmable on-board button (some ESP32-S3) | GPIO45 | [`onboard_button_io45`](pvbrain2/template/device_onboard_button_io45.yaml) |
| Inputs / outputs | WK2168 pins as inputs, outputs and switches | WK2168 | [`binary_sensor`](pvbrain2/template/weikai_based/weikai_binary_sensor.yaml) · [`binary_sensor_x8`](pvbrain2/template/weikai_based/weikai_binary_sensor_x8.yaml) · [`binary_optocouplor`](pvbrain2/template/weikai_based/weikai_binary_optocouplor.yaml) · [`binary_optocouplor_x8`](pvbrain2/template/weikai_based/weikai_binary_optocouplor_x8.yaml) · [`output`](pvbrain2/template/weikai_based/weikai_output.yaml) · [`switch`](pvbrain2/template/weikai_based/weikai_switch.yaml) |
| Heating (Fil Pilote) | 1 to 8 zones ([documentation](pvbrain2/addons/fil_pilote/README.md)) | SX1509 | [`x1`](pvbrain2/addons/fil_pilote/device_fp_x1.yaml) · [`x2`](pvbrain2/addons/fil_pilote/device_fp_x2.yaml) · [`x3`](pvbrain2/addons/fil_pilote/device_fp_x3.yaml) · [`x4`](pvbrain2/addons/fil_pilote/device_fp_x4.yaml) · [`x5`](pvbrain2/addons/fil_pilote/device_fp_x5.yaml) · [`x6`](pvbrain2/addons/fil_pilote/device_fp_x6.yaml) · [`x7`](pvbrain2/addons/fil_pilote/device_fp_x7.yaml) · [`x8`](pvbrain2/addons/fil_pilote/device_fp_x8.yaml) |
| Heating (Fil Pilote) | 4 zones on a remote SX1509, and the single-zone building block | SX1509 | [`x4 remote 0–7`](pvbrain2/addons/fil_pilote/device_fp_x4_deported_sx_0_to_7.yaml) · [`x4 remote 8–15`](pvbrain2/addons/fil_pilote/device_fp_x4_deported_sx_8_to_15.yaml) · [`fp_zone`](pvbrain2/addons/fil_pilote/device_fp_zone.yaml) |

<p align="right"><a href="#available-integrations">⬆️ Back to the index</a></p>

## Communication and buses

| Function | Description | Package(s) |
|:---|:---|:---|
| Modbus | RTU bus, and Modbus TCP | [`modbus`](pvbrain2/base/device_modbus.yaml) · [`modbus_tcp`](pvbrain2/base/device_modbus_tcp.yaml) |
| CAN bus | ESP32 native controller, MCP2515 | [`canbus_esp32can`](pvbrain2/base/device_canbus_esp32can.yaml) · [`canbus_mcp2515`](pvbrain2/base/device_canbus_mcp2515.yaml) |
| CAN bus | Virtual CAN BMS sent to an inverter | [`virtual_canbus`](pvbrain2/translation/jkbms2canbus/device_virtual_canbus.yaml) |
| LoRa | Reyax RYLR998 (full and basic) | [`rylr998`](pvbrain2/lora/reyax/device_rylr998.yaml) · [`rylr998_basic`](pvbrain2/lora/reyax/device_rylr998_basic.yaml) |
| UART expander | WK2168 (8 serial ports), SPI or I²C | [`wk2168_spi`](pvbrain2/base/device_wk2168_spi.yaml) · [`wk2168_i2c`](pvbrain2/base/device_wk2168_i2c.yaml) |
| UART expander | WK2132 (2 serial ports), SPI or I²C | [`wk2132_spi`](pvbrain2/base/device_wk2132_spi.yaml) · [`wk2132_i2c`](pvbrain2/base/device_wk2132_i2c.yaml) |
| UART expander | 4 more ports with the WK2168 add-on board | [`wk2168_addon_spi`](pvbrain2/addons/uart_extender_addon/device_wk2168_addon_spi.yaml) |
| ESP32 UARTs | The 3 hardware UARTs | [`uart_esp`](pvbrain2/base/device_uart_esp.yaml) |
| Internal buses | I²C, SPI, 1-Wire, SX1509 I/O expanders | [`bus_i2c0`](pvbrain2/base/device_bus_i2c0.yaml) · [`bus_spi1`](pvbrain2/base/device_bus_spi1.yaml) · [`bus_one_wire`](pvbrain2/base/device_bus_one_wire.yaml) · [`sx1509`](pvbrain2/base/device_sx1509.yaml) |

<p align="right"><a href="#available-integrations">⬆️ Back to the index</a></p>

## Environment and comfort

| Function | Description | Package(s) |
|:---|:---|:---|
| Climate | BME280, BMP280 | [`bme280`](pvbrain2/environmental/bme280/device_bme_280.yaml) · [`bmp280`](pvbrain2/environmental/bmp280/device_bmp_280.yaml) |
| Temperature | Dallas 1-Wire probes | [`dallas`](pvbrain2/environmental/dallas/device_dallas.yaml) |
| Irradiance | Infwin UM-PYR20 pyranometer (Modbus) | [`pyr20`](pvbrain2/environmental/pyranometer/infwin/device_pyr20.yaml) |
| Safety | HD-T101 AC leakage current sensor (Modbus) | [`hd_t101`](pvbrain2/miscellaneous/ac_leakage/HD-T101/device_hd_t101.yaml) |
| Ventilation | PWM fan with speed measurement | [`pwm_fan`](pvbrain2/environmental/fan/device_pwm_fan.yaml) |
| Sun | Sun position, sunrise and sunset | [`sun`](pvbrain2/environmental/sun/device_sun.yaml) |
| Light | Impulse relay (teleruptor), WS2812B with WLED | [`teleruptor`](pvbrain2/environmental/light/teleruptor/device_teleruptor.yaml) · [`ws2812b`](pvbrain2/environmental/light/wled/device_ws2812b.yaml) |
| Light effects | Addressable and monochrome effects | [`addressable_monoled`](pvbrain2/environmental/light/effects/addressable_monoled.yaml) · [`monochrome`](pvbrain2/environmental/light/effects/monochrome.yaml) |
| Sound | RTTTL buzzer | [`rtttl_buzzer`](pvbrain2/environmental/rtttl/device_rtttl_buzzer.yaml) |

<p align="right"><a href="#available-integrations">⬆️ Back to the index</a></p>

## Automations, calculations and services

| Function | Description | Package(s) |
|:---|:---|:---|
| ATS control | On minimum cell voltage, or on total battery voltage | [`min cell voltage`](pvbrain2/actions/ats_control/action_ats_control_grid_tied_on_min_cell_voltage.yaml) · [`total voltage`](pvbrain2/actions/ats_control/action_ats_control_offgrid_grid_on_total_voltage.yaml) |
| Grid control | Off-grid / grid-tied switching on state of charge | [`on SOC`](pvbrain2/actions/grid_tied_control/action_offgrid_grid_tied_on_soc.yaml) |
| Fan control | Fan driven by the position of the sun | [`fan with sun`](pvbrain2/actions/fan_control/action_fan_control_with_sun.yaml) |
| Solar statistics | Production, off-grid residual production, routing per channel, relative error | [`production`](pvbrain2/template/sensors/solar_production/device_solar_production.yaml) · [`residual`](pvbrain2/template/sensors/offgrid_residual_solar_production/device_offgrid_residual_solar_production.yaml) · [`routing`](pvbrain2/template/sensors/solar_routing_stats/solar_routing_per_channel.yaml) · [`relative_error`](pvbrain2/template/sensors/relative_error.yaml) |
| Power totals | Sum of 2 to 6 powers | [`2`](pvbrain2/template/sensors/total_2powers.yaml) · [`3`](pvbrain2/template/sensors/total_3powers.yaml) · [`4`](pvbrain2/template/sensors/total_4powers.yaml) · [`5`](pvbrain2/template/sensors/total_5powers.yaml) · [`6`](pvbrain2/template/sensors/total_6powers.yaml) |
| Energy totals | Sum of 2 to 6 energies | [`2`](pvbrain2/template/sensors/total_2energies.yaml) · [`3`](pvbrain2/template/sensors/total_3energies.yaml) · [`4`](pvbrain2/template/sensors/total_4energies.yaml) · [`5`](pvbrain2/template/sensors/total_5energies.yaml) · [`6`](pvbrain2/template/sensors/total_6energies.yaml) |
| Peak power | Share of the installed peak power (Wp) currently produced | [`watt-peak`](pvbrain2/template/watt_crete_based/template_watt_crete_based.yaml) |
| Electricity price | Cost according to the grid tariff | [`grid price`](pvbrain2/template/grid_price/template_grid_price.yaml) |
| Weather | Altitude, dew point and pressure from a BME sensor | [`BME based`](pvbrain2/template/bme_based/template_bme_based.yaml) |
| Serial tools | Change ESP32 UART speed without reflashing; wake up Pylontech communication | [`UART hot change`](pvbrain2/template/uart_hot_change/template_uart_hot_change.yaml) · [`Pylontech init`](pvbrain2/template/set_communication_for_pylontech/set_communication_for_pylontech.yaml) |
| Filtering | Statistics sensor component | [`statistics`](pvbrain2/miscellaneous/statistics/device_statistics.yaml) |
| Cloud (optional) | Upload to PVOutput.org | [`pvoutput`](pvbrain2/miscellaneous/pvoutput/device_pvoutput.yaml) |

<p align="right"><a href="#available-integrations">⬆️ Back to the index</a></p>

## System building blocks

| Function | Description | Package(s) |
|:---|:---|:---|
| Base | Main PVbrain2 configuration (buses and expanders) | [`base`](pvbrain2/base/device_base.yaml) |
| Boards | ESP32-S3 DevKitC-1, RGB LED on GPIO38 or GPIO48 | [`LED 38`](pvbrain2/board/board_ESP32-S3_DevKitC-1_LED-38.yaml) · [`LED 48`](pvbrain2/board/board_ESP32-S3_DevKitC-1_LED-48.yaml) |
| Board options | Common, Wi-Fi, Ethernet information, PSRAM, status LED | [`base`](pvbrain2/board/board_base.yaml) · [`Wi-Fi`](pvbrain2/board/board_base_wifi.yaml) · [`Ethernet info`](pvbrain2/board/board_base_ethernet.yaml) · [`PSRAM`](pvbrain2/board/board_options_ESP32-S3_PSRAM.yaml) · [`RGB status`](pvbrain2/board/board_options_rgb_led_status.yaml) |
| Status LEDs | RGB status LED, on-board LED strip | [`rgb_led_status`](pvbrain2/base/device_rgb_led_status.yaml) · [`out_board_led_strip`](pvbrain2/base/device_out_board_led_strip.yaml) |
| Memory and debug | Force PSRAM, debug sensors with or without PSRAM | [`force PSRAM`](pvbrain2/base/config_force_psram.yaml) · [`debug`](pvbrain2/base/device_debug.yaml) · [`debug_no_psram`](pvbrain2/base/device_debug_no_psram.yaml) |

<p align="right"><a href="#available-integrations">⬆️ Back to the index</a></p>

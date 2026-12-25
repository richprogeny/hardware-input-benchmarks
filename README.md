# Hardware Input Benchmarks (Open Reference Dataset)

Curated open engineering specifications covering **40 controllers/handhelds**, **50 gaming & productivity mice**, and **40 keyboards** — focused on real stick circularity/deadzone expectations, mouse switch double-click bounce thresholds, and keyboard chatter windows.

All datasets are structured JSON under [`data/`](./data/) for warranty tooling, marketplace inspection checklists, and input diagnostics research. Interactive browser-based tests matching each device preset run locally (zero uploads) at [testinput.com](https://testinput.com/).

## Controller Stick Circularity & Deadzone Benchmarks (`data/controllers.json`)

| Model | Sensor Type | Typical Circularity Error | Rec. Deadzone | Live Test |
|---|---|---|---|---|
| PS5 DualSense (CFI-ZCT1W) | ALPS Potentiometer | 7% - 9% | 5% - 10% | [Test](https://testinput.com/gamepad-test/ps5-dualsense-stick-drift/) |
| PS5 DualSense Edge | ALPS Potentiometer (Replaceable Module) | 6% - 8% | 4% - 8% | [Test](https://testinput.com/gamepad-test/ps5-dualsense-edge-deadzone/) |
| PS4 DualShock 4 (CUH-ZCT2) | ALPS Potentiometer | 8% - 11% | 6% - 12% | [Test](https://testinput.com/gamepad-test/ps4-dualshock-4-stick-drift/) |
| Xbox Series X/S Wireless (Model 1914) | ALPS Potentiometer | 9% - 13% | 6% - 12% | [Test](https://testinput.com/gamepad-test/xbox-series-x-stick-drift/) |
| Xbox Elite Series 2 | ALPS Potentiometer (Adjustable Tension) | 8% - 12% | 5% - 10% | [Test](https://testinput.com/gamepad-test/xbox-elite-series-2-deadzone/) |
| Nintendo Switch Joy-Con (L/R) | Compact Sliding Carbon Track | 7% - 12% | 8% - 15% | [Test](https://testinput.com/gamepad-test/nintendo-switch-joycon-drift/) |
| Nintendo Switch Pro Controller | ALPS Potentiometer | 8% - 12% | 6% - 12% | [Test](https://testinput.com/gamepad-test/nintendo-switch-pro-controller-drift/) |
| Steam Deck (LCD) | ALPS Potentiometer (Capacitive Top) | 6% - 10% | 6% - 12% | [Test](https://testinput.com/gamepad-test/steam-deck-stick-drift/) |
| Steam Deck OLED | Revised ALPS Potentiometer (Capacitive) | 5% - 9% | 5% - 9% | [Test](https://testinput.com/gamepad-test/steam-deck-oled-deadzone/) |
| ROG Ally (RC71L) | ALPS Potentiometer | 6% - 10% | 6% - 10% | [Test](https://testinput.com/gamepad-test/asus-rog-ally-deadzone/) |
| ROG Ally X (RC72LA) | Reinforced ALPS Potentiometer | 5% - 8% | 4% - 8% | [Test](https://testinput.com/gamepad-test/asus-rog-ally-x-stick-drift/) |
| Legion Go (8APU1) | Hall Effect Joystick | 1% - 3% | 2% - 5% | [Test](https://testinput.com/gamepad-test/lenovo-legion-go-stick-test/) |
| MSI Claw A1M | Hall Effect Joystick | 1% - 4% | 2% - 6% | [Test](https://testinput.com/gamepad-test/msi-claw-hall-effect-test/) |
| Ultimate Bluetooth / 2.4g (Hall Effect) | Hall Effect (Gulikit) | 0.5% - 2.5% | 1% - 4% | [Test](https://testinput.com/gamepad-test/8bitdo-ultimate-hall-effect-test/) |
| 8BitDo Pro 2 (Hall Effect Edition) | Hall Effect (or Legacy ALPS) | 1% - 4% | 2% - 6% | [Test](https://testinput.com/gamepad-test/8bitdo-pro-2-stick-drift/) |

See [`data/controllers.json`](./data/controllers.json) for all 40 records and RMA threshold notes.

## Mouse Switch Bounce & Polling Benchmarks (`data/mice.json`)

| Model | Switch Type | Bounce Threshold | Max Polling | Live Test |
|---|---|---|---|---|
| Logitech G Pro X Superlight | Omron D2FC-F-7N (20M) Mechanical | <25ms | 1000Hz | [Test](https://testinput.com/mouse-test/logitech-g-pro-x-superlight-double-click/) |
| Logitech G Pro X Superlight 2 | LIGHTFORCE Hybrid Optical-Mechanical | <15ms | 8000Hz | [Test](https://testinput.com/mouse-test/logitech-g-pro-x-superlight-2-polling/) |
| Logitech G502 Hero | Omron D2FC-F-K (50M) Mechanical | <30ms | 1000Hz | [Test](https://testinput.com/mouse-test/logitech-g502-hero-double-click/) |
| Logitech G502 X / G502 X Plus | LIGHTFORCE Hybrid Optical-Mechanical | <15ms | 1000Hz | [Test](https://testinput.com/mouse-test/logitech-g502-x-switch-test/) |
| Logitech G305 Lightspeed | Omron D2FC-F-7N (10M) Mechanical | <30ms | 1000Hz | [Test](https://testinput.com/mouse-test/logitech-g305-lightspeed-double-click/) |
| Razer Viper V3 Pro | Razer Optical Gen-3 | <12ms | 8000Hz | [Test](https://testinput.com/mouse-test/razer-viper-v3-pro-8000hz-polling/) |
| Razer DeathAdder V3 Pro | Razer Optical Gen-3 | <12ms | 8000Hz | [Test](https://testinput.com/mouse-test/razer-deathadder-v3-pro-click-test/) |
| Razer Basilisk V3 | Razer Optical Gen-2 | <15ms | 1000Hz | [Test](https://testinput.com/mouse-test/razer-basilisk-v3-scroll-encoder-test/) |
| Pulsar X2V2 | Raisha Optical Switches | <15ms | 4000Hz | [Test](https://testinput.com/mouse-test/pulsar-x2v2-double-click/) |
| Lamzu Atlantis OG V2 / 4K | Huano Transparent Blue Shell Pink Dot | <20ms | 4000Hz | [Test](https://testinput.com/mouse-test/lamzu-atlantis-polling-test/) |
| Zowie EC2-CW | Huano Black Shell Blue Dot (Mechanical) | <20ms | 1000Hz | [Test](https://testinput.com/mouse-test/zowie-ec2-cw-click-latency/) |
| Finalmouse UltralightX (ULX) | Omron D2FC-F-K (20M) / Custom Tuned | <20ms | 8000Hz | [Test](https://testinput.com/mouse-test/finalmouse-ulx-polling-test/) |
| SteelSeries Aerox 3 Wireless | Golden Micro IP54 Mechanical | <25ms | 1000Hz | [Test](https://testinput.com/mouse-test/steelseries-aerox-3-double-click/) |
| Apple Magic Mouse (USB-C / Lightning) | Tactile Dome Switch + Multi-Touch Surface | <35ms | 125Hz | [Test](https://testinput.com/mouse-test/apple-magic-mouse-click-test/) |
| Logitech MX Master 3S | Silent Microswitch (Low-Noise Tactile) | <30ms | 125Hz | [Test](https://testinput.com/mouse-test/logitech-mx-master-3s-click-test/) |

See [`data/mice.json`](./data/mice.json) for all 50 records including scroll-encoder watchpoints.

## Keyboard Chatter & Rollover Benchmarks (`data/keyboards.json`)

| Model | Switch Architecture | Chatter Window | Rollover | Live Test |
|---|---|---|---|---|
| Keychron K2 (V2 / HE) | Hot-swap Mechanical (Gateron) | <40ms | NKRO (Wired) / 6KRO (BT) | [Test](https://testinput.com/keyboard-test/keychron-k2-key-chatter/) |
| Keychron Q1 Pro | Gasket Hot-swap Mechanical | <40ms | Full NKRO (Wired) / 6KRO (BT) | [Test](https://testinput.com/keyboard-test/keychron-q1-pro-nkro-test/) |
| Wooting 60HE / 60HE+ | Hall Effect Magnetic (Lekker) | <25ms | Full NKRO (Analog 1000Hz) | [Test](https://testinput.com/keyboard-test/wooting-60he-rapid-trigger-test/) |
| Wooting 80HE | Hall Effect Magnetic (Lekker V2) | <25ms | Full NKRO (True 8000Hz) | [Test](https://testinput.com/keyboard-test/wooting-80he-actuation-test/) |
| MacBook Pro/Air (2016-2019 Butterfly) | Butterfly Scissor Mechanism | <45ms | 6KRO (Internal USB/SPI) | [Test](https://testinput.com/keyboard-test/macbook-butterfly-keyboard-double-typing/) |
| MacBook Pro 14"/16" (M1-M4 Magic) | Magic Scissor Mechanism | <40ms | 6KRO (Internal SPI) | [Test](https://testinput.com/keyboard-test/macbook-pro-m1-m4-keyboard-test/) |
| Corsair K70 RGB (Pro / MK.2) | Cherry MX / OPX Optical | <40ms | Full NKRO (Up to 8000Hz) | [Test](https://testinput.com/keyboard-test/corsair-k70-key-chatter/) |
| Razer Huntsman Mini (60%) | Razer Optical (Linear Red / Clicky Purple) | <25ms | Full NKRO | [Test](https://testinput.com/keyboard-test/razer-huntsman-mini-optical-test/) |
| Logitech G915 / G915 TKL | Low-Profile GL Mechanical (Kailh Choc) | <45ms | Full NKRO (Lightspeed/USB) | [Test](https://testinput.com/keyboard-test/logitech-g915-double-typing/) |
| NuPhy Air75 (V1 / V2) | Low-Profile Hot-Swap Mechanical (Gateron) | <40ms | NKRO (Wired) / 6KRO (BT) | [Test](https://testinput.com/keyboard-test/nuphy-air75-chatter-test/) |
| Anne Pro 2 | Soldered Mechanical (Gateron/Kailh/Cherry) | <40ms | Full NKRO (Wired) | [Test](https://testinput.com/keyboard-test/anne-pro-2-key-test/) |
| Ducky One 3 (Mini / SF / TKL) | Hot-swap Mechanical (Cherry MX) | <40ms | Full NKRO | [Test](https://testinput.com/keyboard-test/ducky-one-3-chatter-test/) |
| HHKB Professional Hybrid | Topre Electro-Capacitive (45g) | <35ms | 6KRO (USB/BT) | [Test](https://testinput.com/keyboard-test/hhkb-topre-key-test/) |
| ThinkPad Internal Keyboard (T/X/P Series) | Precision Scissor Mechanism | <40ms | 6KRO (PS/2 / Internal) | [Test](https://testinput.com/keyboard-test/thinkpad-keyboard-key-test/) |
| Keychron V1 / V1 Max | Hot-swap Mechanical (K Pro / Jupiter) | <40ms | Full NKRO (Wired) | [Test](https://testinput.com/keyboard-test/keychron-v1-chatter-test/) |

See [`data/keyboards.json`](./data/keyboards.json) for all 40 records.

## Standalone Python CLI (`cli/check_polling.py`)

Zero-dependency helper for analyzing timestamped input events (polling cadence in Hz, jitter, and switch bounce/chatter anomalies):

```bash
python3 cli/check_polling.py --self-test
python3 cli/check_polling.py --input events.csv --threshold-ms 25
```

## License

MIT — contributions, hardware revision corrections, and sensor test logs welcome via pull request.

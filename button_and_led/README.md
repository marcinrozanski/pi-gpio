# Button and LED

This example toggles an LED each time a pushbutton is pressed. It uses
`RPi.GPIO` in BCM numbering mode.

## Hardware and wiring

- Raspberry Pi
- 1 LED
- 1 x 220 ohm current-limiting resistor
- 1 momentary pushbutton
- Breadboard and jumper wires

| Connection | Raspberry Pi pin |
| --- | --- |
| 3.3 V to LED anode (long leg) | Physical pin 1 |
| LED cathode (short leg) through the resistor to LED output | BCM GPIO 17, physical pin 11 |
| One side of the pushbutton | BCM GPIO 18, physical pin 12 |
| Other side of the pushbutton | GND, for example physical pin 6 |

Wire the LED and resistor in series:

```text
3.3 V (physical pin 1) -> LED anode (+)
LED cathode (-) -> 220 ohm resistor -> GPIO 17 (physical pin 11)
```

Connect the pushbutton between GPIO 18 and GND. The program enables an internal
pull-up on GPIO 18, so no external pull-up resistor is needed. Pressing the
button pulls the input LOW.

## Run

From the project root:

```bash
python3 button_and_led/main.py
```

Each button press toggles the LED. The script debounces presses for 200 ms.
Press `Ctrl+C` to stop; it turns the LED off and releases the GPIO resources.

The LED is active-low in this circuit: GPIO 17 LOW turns it on, and HIGH turns
it off.

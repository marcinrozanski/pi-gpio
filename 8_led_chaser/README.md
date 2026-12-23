# Eight-LED chaser

This example lights eight LEDs one at a time, moving through the GPIO pins
and then back in reverse. It uses `RPi.GPIO` in BCM numbering mode.

## Hardware and wiring

- Raspberry Pi
- 8 LEDs
- 8 x 220 ohm current-limiting resistors (one per LED)
- Breadboard and jumper wires

![Photo of the eight-LED chaser circuit](media/wiring.jpg)

![Eight-LED chaser running](media/led_chaser.gif)

Connect each LED and resistor in series between 3.3 V and its listed GPIO pin:

```text
3.3 V -> LED anode (long leg)
LED cathode (short leg) -> 220 ohm resistor -> GPIO output
```

The script's BCM-to-physical pin mapping is:

| BCM GPIO | Physical pin |
| ---: | ---: |
| 17 | 11 |
| 18 | 12 |
| 27 | 13 |
| 22 | 15 |
| 23 | 16 |
| 24 | 18 |
| 25 | 22 |
| 4 | 7 |

Use the 3.3 V pin (physical pin 1 or 17) as the supply for the LED anodes.
Each LED must have its own series resistor. The LEDs are active-low: setting
the corresponding GPIO LOW turns it on, and HIGH turns it off.

## Run

From the project root:

```bash
python3 8_led_chaser/main.py
```

The sequence advances every 0.07 seconds. Press `Ctrl+C` to stop; the script
sets all LED pins HIGH (off) and releases the GPIO resources.

# Eight-LED PWM light show

This example uses software PWM to fade and animate the same eight active-low
LEDs as the [eight-LED chaser](../8_led_chaser/README.md). Its repeating show
includes a breathing fade, a traveling brightness wave, a comet with a dimming
tail, and randomized sparkles.

## Hardware and wiring

Use the same circuit as the eight-LED chaser:

- Raspberry Pi
- 8 LEDs
- 8 x 220 ohm current-limiting resistors (one per LED)
- Breadboard and jumper wires

For each LED, connect its anode (long leg) to 3.3 V and its cathode (short leg)
through its own resistor to a GPIO output:

```text
3.3 V -> LED anode (+)
LED cathode (-) -> 220 ohm resistor -> GPIO output
```

The script uses BCM GPIO pins `17, 18, 27, 22, 23, 24, 25, 4`, matching the
physical pins in the [chaser wiring table](../8_led_chaser/README.md#hardware-and-wiring).
The LEDs are active-low. PWM is inverted in the script so 0% brightness keeps
the pin HIGH (off), while 100% brightness drives it LOW (on).

## Run

From the project root:

```bash
python3 8_led_light_show/main.py
```

Each effect runs for a 10-second interval. The active effect is printed to the
console as the show repeats. Press `Ctrl+C` to stop; the script stops PWM,
cleans up GPIO, and leaves the LEDs off.

`RPi.GPIO` software PWM is used, so timing may vary slightly with system load.

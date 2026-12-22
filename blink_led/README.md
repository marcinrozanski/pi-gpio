# Blink an LED with Raspberry Pi GPIO

This example switches an LED on and off every 0.5 seconds using a Raspberry
Pi and the `RPi.GPIO` Python library.

## Hardware

- Raspberry Pi
- 1 LED
- 1 x 220 ohm resistor
- Breadboard and jumper wires

The script uses physical pin 11 (BCM/GPIO 17) as a low-side switch with the
BOARD pin numbering scheme:

![Photo of the LED circuit and GPIO header wiring](wiring.jpg)

The GPIO extension board shown in the photo is from SunFounder’s Super Kit for
Raspberry Pi.

```text
Raspberry Pi physical pin 1 (3.3V) -> longer LED leg (anode, +)
Shorter LED leg (cathode, -) -> 220 ohm resistor -> physical pin 11 (GPIO 17)
```

The wiring shown in the photo uses:

- A red jumper from physical pin 1 (3.3 V) directly to the longer LED leg.
- A blue jumper from the 220 ohm resistor/shorter-leg side to physical pin 11
  (GPIO 17).
- A 220 ohm resistor in series between the LED cathode and GPIO pin 11.
- The red LED in the center of the breadboard.

Connect the LED as follows:

1. Connect physical pin 1 (3.3 V) directly to the longer LED leg (the anode,
   `+`).
2. Connect the shorter LED leg (the cathode, `-`) to one end of the 220 ohm
   resistor.
3. Connect the other end of the resistor to physical pin 11 (GPIO 17).

The resistor limits the current through the LED and protects it from damage.
The tested behavior is active-low: GPIO LOW turns the LED on, and GPIO HIGH
turns it off. The blinking script starts HIGH (off), alternates LOW (on) and
HIGH (off), and returns to HIGH (off) when stopped with `Ctrl+C`.

## Run the example

From the project directory:

```bash
python3 blink_led/blink_led.py
```

The LED blinks continuously. Press `Ctrl+C` to stop the program. The script
then switches the LED off and releases the GPIO pins with `GPIO.cleanup()`.

## Test the GPIO state

To check which GPIO state lights your LED, run:

```bash
python3 blink_led/test_led_state.py
```

The script holds physical pin 11 LOW first (LED on), then switches it HIGH
(LED off). Press Enter at each prompt to move between the states and finish;
the script releases the GPIO pin.

## Configuration

The settings are defined near the top of
[`blink_led.py`](./blink_led.py):

```python
led_pin = 11       # Physical/BOARD pin number
blink_time = 0.5   # Seconds on and seconds off
```

To change the LED connection, update `led_pin` and connect the LED and resistor
to the selected output pin. Always keep a resistor in series with the LED.

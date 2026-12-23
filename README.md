# Raspberry Pi GPIO Experiments

A small collection of Raspberry Pi GPIO experiments written for Debian-based
Linux systems, including Raspberry Pi OS.

The GPIO extension board and most the of components used here come from [SunFounder](https://www.sunfounder.com/)’s Super Kit for Raspberry Pi.

Majority of code is based on https://github.com/sunfounder/Sunfounder_SuperKit_Python_code_for_RaspberryPi

## Experiments

| Experiment | Hardware | Description |
| --- | --- | --- |
| [Blink LED](blink_led/) | LED and 220 ohm resistor | Blinks an LED using GPIO pin 11 |
| [Button and LED](button_and_led/) | Pushbutton, LED, and 220 ohm resistor | Toggles the LED on each button press |
| [Eight-LED chaser](8_led_chaser/) | 8 LEDs and 8 x 220 ohm resistors | Lights LEDs in sequence and back |
| [Eight-LED PWM light show](8_led_light_show/) | 8 LEDs and 8 x 220 ohm resistors | Fades and animates LEDs with software PWM |

## Blink LED

The basic LED example uses physical pin 11 (BCM/GPIO 17) as the switched
connection and physical pin 1 (3.3 V) as the supply. The longer LED leg
connects directly to pin 1, and a 220 ohm resistor is connected between the
shorter leg and pin 11:

The tested behavior is active-low: GPIO LOW turns the LED on and GPIO HIGH
turns it off.

```bash
python3 blink_led/main.py
```

See the [blink LED instructions](blink_led/README.md) for the wiring diagram,
parts, and configuration details.

## Button and LED

Run the button-controlled LED example from the project root:

```bash
python3 button_and_led/main.py
```

See the [button and LED instructions](button_and_led/README.md) for wiring and
pin details.

## Eight-LED chaser

Run the eight-LED sequence from the project root:

```bash
python3 8_led_chaser/main.py
```

See the [eight-LED instructions](8_led_chaser/README.md) for wiring and GPIO pin
mapping.

## Eight-LED PWM light show

Run the PWM light show from the project root:

```bash
python3 8_led_light_show/main.py
```

See the [PWM light-show instructions](8_led_light_show/README.md) for wiring
and details about the animation.

## GPIO setup on Debian GNU/Linux 13 (Trixie)

On Debian 13, install the GPIO package required by your selected GPIO library,
then verify the WiringPi command-line tools:

```bash
sudo apt update
sudo apt install wiringpi
gpio -v
gpio readall
```

Package availability can differ by Raspberry Pi OS or Debian image. If the
package is unavailable, build WiringPi from source:

```bash
git clone https://github.com/WiringPi/WiringPi.git
cd WiringPi
./build debian
sudo apt install ./wiringpi_*.deb
```

The `gpio readall` command prints the physical, BCM, and WiringPi pin numbers
and is useful for confirming the board layout.

## Sample WiringPi output

The following output is from a Raspberry Pi 4B:

```
$ gpio -v
gpio version: 3.20
Copyright (c) 2012–2019 Gordon Henderson; 2019–2026 Contributors
This is free software with ABSOLUTELY NO WARRANTY.
For details type: gpio -warranty

Hardware details:
  Type: Pi 4B, Revision: 04, Memory: 4096MB, Maker: Sony UK

System details:
  * Device tree present.
      Model: Raspberry Pi 4 Model B Rev 1.4
  * Supports full  user-level GPIO access via memory.
  * Supports basic user-level GPIO access via /dev/gpiomem.
  * Supports basic user-level GPIO access via /dev/gpiochip (slow).
$
$ gpio readall
 +-----+-----+---------+------+---+---Pi 4B--+---+------+---------+-----+-----+
 | BCM | wPi |   Name  | Mode | V | Physical | V | Mode | Name    | wPi | BCM |
 +-----+-----+---------+------+---+----++----+---+------+---------+-----+-----+
 |     |     |    3.3v |      |   |  1 || 2  |   |      | 5v      |     |     |
 |   2 |   8 |   SDA.1 |   IN | 1 |  3 || 4  |   |      | 5v      |     |     |
 |   3 |   9 |   SCL.1 |   IN | 1 |  5 || 6  |   |      | 0v      |     |     |
 |   4 |   7 | GPIO. 7 |   IN | 1 |  7 || 8  | 1 | IN   | TxD     | 15  | 14  |
 |     |     |      0v |      |   |  9 || 10 | 1 | IN   | RxD     | 16  | 15  |
 |  17 |   0 | GPIO. 0 |   IN | 1 | 11 || 12 | 0 | IN   | GPIO. 1 | 1   | 18  |
 |  27 |   2 | GPIO. 2 |   IN | 0 | 13 || 14 |   |      | 0v      |     |     |
 |  22 |   3 | GPIO. 3 |   IN | 0 | 15 || 16 | 0 | IN   | GPIO. 4 | 4   | 23  |
 |     |     |    3.3v |      |   | 17 || 18 | 0 | IN   | GPIO. 5 | 5   | 24  |
 |  10 |  12 |    MOSI |   IN | 0 | 19 || 20 |   |      | 0v      |     |     |
 |   9 |  13 |    MISO |   IN | 0 | 21 || 22 | 0 | IN   | GPIO. 6 | 6   | 25  |
 |  11 |  14 |    SCLK |   IN | 0 | 23 || 24 | 1 | IN   | CE0     | 10  | 8   |
 |     |     |      0v |      |   | 25 || 26 | 1 | IN   | CE1     | 11  | 7   |
 |   0 |  30 |   SDA.0 |   IN | 1 | 27 || 28 | 1 | IN   | SCL.0   | 31  | 1   |
 |   5 |  21 | GPIO.21 |   IN | 1 | 29 || 30 |   |      | 0v      |     |     |
 |   6 |  22 | GPIO.22 |   IN | 1 | 31 || 32 | 0 | IN   | GPIO.26 | 26  | 12  |
 |  13 |  23 | GPIO.23 |   IN | 0 | 33 || 34 |   |      | 0v      |     |     |
 |  19 |  24 | GPIO.24 |   IN | 0 | 35 || 36 | 0 | IN   | GPIO.27 | 27  | 16  |
 |  26 |  25 | GPIO.25 |   IN | 0 | 37 || 38 | 0 | IN   | GPIO.28 | 28  | 20  |
 |     |     |      0v |      |   | 39 || 40 | 0 | IN   | GPIO.29 | 29  | 21  |
 +-----+-----+---------+------+---+----++----+---+------+---------+-----+-----+
 | BCM | wPi |   Name  | Mode | V | Physical | V | Mode | Name    | wPi | BCM |
 +-----+-----+---------+------+---+---Pi 4B--+---+------+---------+-----+-----+
$
```

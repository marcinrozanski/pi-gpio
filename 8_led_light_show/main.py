#!/usr/bin/env python3
import math
import random
import time

import RPi.GPIO as GPIO


PINS = (17, 18, 27, 22, 23, 24, 25, 4)
PWM_FREQUENCY = 200
FRAME_DELAY = 0.025


def set_levels(channels, brightness_levels):
    for channel, brightness in zip(channels, brightness_levels):
        brightness = max(0.0, min(100.0, brightness))
        channel.ChangeDutyCycle(100.0 - brightness)


def set_all(channels, brightness):
    set_levels(channels, [brightness] * len(channels))


def breathing(channels):
    for _ in range(2):
        for frame in range(201):
            phase = 2.0 * math.pi * frame / 200.0
            brightness = 50.0 - 50.0 * math.cos(phase)
            set_all(channels, brightness)
            time.sleep(FRAME_DELAY)


def traveling_wave(channels):
    count = len(channels)
    for frame in range(240):
        levels = [
            50.0 + 50.0 * math.sin(
                2.0 * math.pi * frame / 48.0 - 2.0 * math.pi * index / count
            )
            for index in range(count)
        ]
        set_levels(channels, levels)
        time.sleep(FRAME_DELAY)


def comet(channels):
    count = len(channels)
    tail = (100.0, 48.0, 22.0, 8.0)
    for head in range(count * 6):
        levels = []
        for index in range(count):
            distance = (head - index) % count
            levels.append(tail[distance] if distance < len(tail) else 0.0)
        set_levels(channels, levels)
        time.sleep(0.07)


def sparkles(channels):
    count = len(channels)
    for _ in range(160):
        levels = [0.0] * count
        for index in random.sample(range(count), random.randint(1, 3)):
            levels[index] = random.choice((35.0, 60.0, 85.0, 100.0))
        set_levels(channels, levels)
        time.sleep(0.07)


def run_show(channels):
    while True:
        print("Mode: breathing fade", flush=True)
        breathing(channels)
        print("Mode: traveling wave", flush=True)
        traveling_wave(channels)
        print("Mode: comet trail", flush=True)
        comet(channels)
        print("Mode: random sparkles", flush=True)
        sparkles(channels)


def main():
    channels = []
    configured_pins = []
    try:
        GPIO.setmode(GPIO.BCM)
        for pin in PINS:
            GPIO.setup(pin, GPIO.OUT, initial=GPIO.HIGH)
            configured_pins.append(pin)
            channels.append(GPIO.PWM(pin, PWM_FREQUENCY))
            channels[-1].start(100.0)
        run_show(channels)
    except KeyboardInterrupt:
        print("\nLight show stopped.", flush=True)
    finally:
        for index in range(len(channels)):
            channels[index].stop()
        channels.clear()
        for pin in configured_pins:
            GPIO.output(pin, GPIO.HIGH)
        GPIO.cleanup()


if __name__ == "__main__":
    main()

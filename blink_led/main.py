#!/usr/bin/env python3
import RPi.GPIO as GPIO
import time

led_pin = 11

blink_time = 0.5

GPIO.setmode(GPIO.BOARD)
GPIO.setup(led_pin, GPIO.OUT)
GPIO.output(led_pin, GPIO.HIGH)

try:
    while True:
        GPIO.output(led_pin, GPIO.LOW)
        time.sleep(blink_time)
        GPIO.output(led_pin, GPIO.HIGH)
        time.sleep(blink_time)
except KeyboardInterrupt:
    GPIO.output(led_pin, GPIO.HIGH)
    GPIO.cleanup()
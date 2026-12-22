#!/usr/bin/env python3
import RPi.GPIO as GPIO

led_pin = 11

GPIO.setmode(GPIO.BOARD)
GPIO.setup(led_pin, GPIO.OUT)

try:
    GPIO.output(led_pin, GPIO.LOW)
    input("GPIO is LOW (LED ON). Check the LED, then press Enter to test HIGH: ")

    GPIO.output(led_pin, GPIO.HIGH)
    input("GPIO is HIGH (LED OFF). Check the LED, then press Enter to finish: ")
finally:
    GPIO.cleanup()

#!/home/kk7rpi/ads1115-env/bin/python

import board
import busio
import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn

i2c = busio.I2C(board.SCL, board.SDA)
ads = ADS.ADS1115(i2c)
ads.gain = 1

battery = AnalogIn(ads, 1)

DIVIDER_RATIO = 122000 / 22000
CALIBRATION = 1.0082

adc_voltage = battery.voltage
voltage = adc_voltage * DIVIDER_RATIO * CALIBRATION

# APRS telemetry uses integer values from 0 to 255.
value = round(voltage * 10)
value = max(0, min(255, value))

print(value)

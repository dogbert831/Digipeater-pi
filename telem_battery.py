#!/home/kk7rpi/ads1115-env/bin/python

import board
import busio
import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn

i2c = busio.I2C(board.SCL, board.SDA)
ads = ADS.ADS1115(i2c)
ads.gain = 1

# ADS1115 inputs
battery = AnalogIn(ads, 1) # A1 - battery
line = AnalogIn(ads, 2)    # A2 -  AC mains monitor

# battery calibration
BATTERY_DIVIDER = 122000 / 22000
BATTERY_CALIBRATION = 1.0082

# AC voltage calibration
AC_DIVIDER = 122000 / 22000
AC_CALIBRATION = 9.90

# Read battery voltage
battery_adc = battery.voltage
battery_voltage = (battery_adc * BATTERY_DIVIDER * BATTERY_CALIBRATION)

# Read AC voltage
ac_adc = line.voltage
ac_voltage = ac_adc * AC_DIVIDER * AC_CALIBRATION

# APRS telemetry values
# Battery: 10 counts per volt
battery_value = round(battery_voltage * 10)

# AC : 1 count per volt
ac_value = round(ac_voltage)

# Limit values to APRS range (0-255)
battery_value = max(0, min(255, battery_value))
ac_value = max(0, min(255, ac_value))

# Output two space-separated values for Direwolf
print(f"{battery_value} {ac_value}")


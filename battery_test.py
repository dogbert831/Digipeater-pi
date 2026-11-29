import board
import busio
import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn
import time

# Connect to ADS1115
i2c = busio.I2C(board.SCL, board.SDA)
ads = ADS.ADS1115(i2c)
ads.gain = 1

# Battery voltage divider: 100k upper, 22k lower
battery = AnalogIn(ads, 1)
DIVIDER_RATIO = (100000 + 22000) / 22000

while True:
    adc_voltage = battery.voltage
    battery_voltage = adc_voltage * DIVIDER_RATIO * 1.0082

    print(
        f"ADC: {adc_voltage:.3f} V | "
        f"Battery: {battery_voltage:.2f} V"
    )

    time.sleep(5)

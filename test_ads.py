import board
import busio
import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn

i2c = busio.I2C(board.SCL, board.SDA)
ads = ADS.ADS1115(i2c)

for channel in range(4):
    pin = AnalogIn(ads, channel)
    print(f"A{channel}: {pin.voltage:.4f} V")

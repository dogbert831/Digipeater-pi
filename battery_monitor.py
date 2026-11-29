import board
import busio
import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn
import time

i2c = busio.I2C(board.SCL, board.SDA)
ads = ADS.ADS1115(i2c)
ads.gain = 1

battery = AnalogIn(ads, 1)

DIVIDER_RATIO = (100000 + 22000) / 22000
CALIBRATION = 1.0082

while True:
    adc_voltage = battery.voltage
    battery_voltage = adc_voltage * DIVIDER_RATIO * CALIBRATION

    with open("/home/kk7rpi/battery_voltage.txt", "w") as f:
        f.write(f"{battery_voltage:.2f}")

    print(f"Battery: {battery_voltage:.2f} V", flush=True)

    time.sleep(60)

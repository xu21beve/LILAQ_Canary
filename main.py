import time
import scd4x # MicroPython library from https://github.com/peter-l5/MicroPython_SCD4X/tree/main
from servo import Servo # MicroPython library available through PyPI
from machine import I2C, Pin # MicroPython library available through PyPI

''' The following code is credited to peter-l5 (GitHub), and was modified on March 15 by Beverly Xu. '''

# Initialize I2C on GP20 (SDA) and GP21 (SCL)
i2c = machine.I2C(0, sda=Pin(20), scl=Pin(21), freq=100000)   # RaspberryPi pico example

# Initialize servo on GP19 (PWM)
servo = Servo(pin_id=19)

# Create SCD41 device
scd41 = scd4x.SCD4X(i2c)

# Start periodic measurement
scd41.start_periodic_measurement()  # start_low_periodic_measurement() is a lower power alternative
print("SCD41 warming up...")

# Allow time to calibrate
time.sleep(5)

# Report sensor values and update servo position accordingly
# Need to setup WiFi capabilities on the Raspberry Pico 2, to upload data
while True:
    if scd41.data_ready:
        temperature = scd41.temperature
        relative_humidity = scd41.relative_humidity
        co2_ppm_level = scd41.CO2

        if co2_ppm_level < 1000:
            servo.write(0)
        elif co2_ppm_level < 2000:
            servo.write(90)
        else:
            servo.write(180)

        print("CO2:", co2_ppm_level, "ppm")
        print("Temp:", temperature, "°C")
        print("Humidity:", relative_humidity, "%")
        print("Servo angle:", servo.read(), "°")
        print("-----")
    time.sleep(1)
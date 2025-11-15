import machine
import utime
from chittiSat.pressure import *
from chittiSat.assistant import *

i2c = machine.I2C(0,scl = machine.Pin(1),sda=machine.Pin(0))
devices = i2c.scan()

if devices:
    print(devices)

bmp = BMP280(i2c)
calibrate.pressure(bmp)

while True:
    pr = bmp.pressure
    temp = bmp.temperature
    
    dashboard.sendPressure(pr,temp)
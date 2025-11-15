import machine
import utime
from chittiSat.mq2 import *
from chittiSat.assistant import *
from chittiSat.pressure import *
from gyro_fixed_relaxed import MPU6050
import uos
import time

led = machine.Pin(25,machine.Pin.OUT)
sensor = MQ2(pinData = 26)
sensor.calibrate()
i2c = machine.I2C(0,scl = machine.Pin(1), sda = machine.Pin(0))
mpu=MPU6050(i2c)
device = i2c.scan()
if device:
    print(device)
    
bmp = BMP280(i2c)
calibrate.pressure(bmp)
spi = machine.SPI(1, sck= machine.Pin(14), mosi = machine.Pin(15),miso=machine.Pin(12))
sd = SDCard(spi)
uos.mount(sd,'/sd')
print("sd card connected")
print(uos.listdir('/sd'))

















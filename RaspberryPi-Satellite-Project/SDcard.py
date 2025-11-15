import machine
import utime
from chittiSat.sdcard import *
import uos

spi  = machine.SPI(1,sck = machine.Pin(14),mosi = machine.Pin(15), miso = machine.Pin(12))

sd = SDCard(spi)

uos.mount(sd,'/sd')
print("SD CARD CONNECTED")
print(uos.listdir('/sd'))
                   
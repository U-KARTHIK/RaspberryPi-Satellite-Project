import machine
import utime
from chittiSat.mq2 import MQ2
from chittiSat.assistant import *

sensor = MQ2(pinData = 26)
sensor.calibrate()

while True:
    smoke = sensor.readSmoke()
    LPG = sensor.readLPG()
    Methane = sensor.readMethane()
    Hydrogen = sensor.readHydrogen()
    
    dashboard.sendAir(smoke,LPG,Methane,Hydrogen)
    utime.sleep(0.5)
    

import machine
import utime

mq2 = machine.ADC(26)

while True:
    smoke = mq2.read_u16()
    voltage = mq2.read_u16() * 0.000056
    print("Smoke:",smoke)
    print("Voltage:",voltage,"V")
    utime.sleep(0.5)
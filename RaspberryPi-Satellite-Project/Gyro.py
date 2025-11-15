import machine
import utime
from gyro_fixed_relaxed import MPU6050 as MyMPU6050  # ✅ Rename for clarity

from chittiSat.assistant import *  # ✅ Needed for dashboard.sendGyro()

i2c = machine.I2C(0, scl=machine.Pin(1), sda=machine.Pin(0))
mpu = MyMPU6050(i2c)



utime.sleep_ms(500)

while True:
    gx = round(mpu.gyro.x, 2)
    gy = round(mpu.gyro.y, 2)
    gz = round(mpu.gyro.z, 2)
    ax = round(mpu.accel.x, 2)
    ay = round(mpu.accel.y, 2)
    az = round(mpu.accel.z, 2)

    # ✅ Use the helper function that knows the exact format
    dashboard.sendGyro(gx, gy, gz, ax, ay, az)

    utime.sleep(0.1)

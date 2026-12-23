# Collect the M5StickS3 accelerometer and gyroscope data at 50 Hz
# and save it to a CSV file on the device
# Runs on the device with uiflow2 (MicroPython)
# Run with: py -m mpremote connect COM4 run src/m5stick/collect_imu.py

import time
import M5
from M5 import *
#must be called before using the IMU
M5.begin()
# wait 10 seconds so i can unplug the cable before recording
print("Unplug the cable now")
time.sleep(10)
FILE_NAME = "/flash/imu_data.csv"

# open the file and write the header
f = open(FILE_NAME, "w")
f.write("t_ms,ax,ay,az,gx,gy,gz\n")

start = time.ticks_ms()
next_time = start

# 50 readings per second for 5 seconds = 250 readings
for i in range(250):
    # wait for the next reading time
    wait = time.ticks_diff(next_time, time.ticks_ms())
    if wait > 0:
        time.sleep_ms(wait)

    M5.update()
    t_ms = time.ticks_diff(time.ticks_ms(), start)
    ax, ay, az = Imu.getAccel()
    gx, gy, gz = Imu.getGyro()

    f.write("{},{:.4f},{:.4f},{:.4f},{:.2f},{:.2f},{:.2f}\n".format(t_ms, ax, ay, az, gx, gy, gz))

    # next reading is 20 ms after the last planned one (1000 / 50 = 20)
    next_time = time.ticks_add(next_time, 20)

f.close()
print("Saved", FILE_NAME)
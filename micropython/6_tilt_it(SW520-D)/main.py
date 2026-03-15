import machine
import utime

switch = machine.Pin(15, machine.Pin.IN)

while True:
    if switch.value() == 0:
        print("switch off")
        utime.sleep(1)
        
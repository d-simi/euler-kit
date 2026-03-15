import machine
import utime

button = machine.Pin(15, machine.Pin.IN)

while True:
    if button.value() == 1:
        print("Button is pressed -- pull down")
        utime.sleep(1)

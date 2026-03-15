import machine
import utime

button = machine.Pin(15, machine.Pin.IN)

while True:
    if button.value() == 0:
        print("Button is pressed -- pull up")
        utime.sleep(1)


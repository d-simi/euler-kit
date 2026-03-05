import machine
import utime

leds = [6,7,8,9,10,11,12,13,14,15]

for i in range(len(leds)):
    leds[i] = machine.Pin(leds[i],machine.Pin.OUT)

while True:
    for led in leds:
        led.toggle()
        utime.sleep(0.2)
        
    for led in leds:
        led.value(1)
        
    utime.sleep(0.5)

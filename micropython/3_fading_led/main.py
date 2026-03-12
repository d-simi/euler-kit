import machine
import utime

"""
eq to:
pwm = machine.PWM(machine.Pin(15))
pwm.freq(1000)
"""

pwm = machine.PWM(machine.Pin(15), 1000)

for brightness in range(0,65535,50):
    pwm.duty_u16(brightness)
    utime.sleep_ms(40)
    
pwm.duty_u16(0)



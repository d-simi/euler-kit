import machine

BIT_16_MAX = 65535
BIT_8_MAX = 255

pin_red = machine.PWM(machine.Pin(15))
pin_green = machine.PWM(machine.Pin(14))
pin_blue = machine.PWM(machine.Pin(13))


pin_red.freq(1000)
pin_green.freq(1000)
pin_blue.freq(1000)


def interval_mapping(curr, min_in, max_in, min_out, max_out):
    return int((curr - min_in) * (max_out - min_out) / (max_in - min_in) + min_out)


def color_to_duty(color):
    return interval_mapping(color, 0, BIT_8_MAX, 0, BIT_16_MAX)

def mix_color(r, g, b):
    pin_red.duty_u16(color_to_duty(r))
    pin_green.duty_u16(color_to_duty(g))
    pin_blue.duty_u16(color_to_duty(b))

mix_color(255,150,50)

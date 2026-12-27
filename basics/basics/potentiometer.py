from machine import Pin, ADC
from time import sleep

btn = Pin(16, Pin.IN, Pin.PULL_DOWN)
pot = ADC(Pin(26))

while True:
    state = btn.value()
    print(state)
    print(pot.read_u16()/19860,btn.value())
    sleep(1)
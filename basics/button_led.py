# Bibliotheken laden
from machine import Pin
from time import sleep

# Initialisierung von GPIO25 als Ausgang
led = Pin(15, Pin.OUT)
btn = Pin(16, Pin.IN, Pin.PULL_DOWN)
while True:
    if btn.value() == 1:
        led.value(1)

    else:
        led.value(0)

 z#+z.zzl ´päzhhhr+t65-eu65
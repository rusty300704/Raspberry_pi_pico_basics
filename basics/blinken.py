# Bibliotheken laden
from machine import Pin
from time import sleep

# Initialisierung von GPIO25 als Ausgang
led_onboard = Pin(16, Pin.OUT)

while True:
    # LED einschalten
    led_onboard.value(1)
    # 5 Sekunden warten
    sleep(3)
    # LED ausschalten
    led_onboard.off()
    sleep(1)
    led_onboard.value(1)
    sleep(3)
    led_onboard.value(0)
    sleep(1)

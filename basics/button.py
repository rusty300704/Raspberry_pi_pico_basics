from machine import Pin
from time import sleep

# Configure pin 15 as input with internal pull-down resistor
btn = Pin(16, Pin.IN, Pin.PULL_DOWN)

try:
    while True:
        # Read button state: 1 = pressed, 0 = not pressed
        state = btn.value()
        print(state)
        sleep(1)  # Small delay to avoid flooding output
except KeyboardInterrupt:
    # Graceful exit when Ctrl+C is pressed in REPL
    print("\nProgram stopped.")

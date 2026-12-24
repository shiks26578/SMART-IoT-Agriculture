#DHT22 code
from machine import Pin
import dht
import time

sensor = dht.DHT22(Pin(4))



sensor.measure()

print("Temperature:", sensor.temperature())
print("Humidity:", sensor.humidity())


#capacitive soil moisture sensor
from machine import Pin, ADC

soil = ADC(Pin(34))
soil.atten(ADC.ATTN_11DB)

reading = soil.read()

print("Soil moisture reading:", reading)

#CODE FOR TWO DHT22 SENSOR

print("Humidity:", sensor.humidity())


#full code

import dht
import machine
import time

# =========================
# DHT22 SENSORS
# =========================

dht1 = dht.DHT22(machine.Pin(4))
dht2 = dht.DHT22(machine.Pin(5))

# =========================
# SOIL MOISTURE SENSORS
# =========================

soil1 = machine.ADC(machine.Pin(34))
soil2 = machine.ADC(machine.Pin(35))

# Set ADC resolution/attenuation
soil1.atten(machine.ADC.ATTN_11DB)
soil2.atten(machine.ADC.ATTN_11DB)

# =========================
# MAIN SENSOR LOOP
# =========================

while True:

    print("\n========== SMART AGRICULTURE ==========")

    # DHT22 SENSOR 1
    try:
        dht1.measure()

        print("\nDHT22 SENSOR 1")
        print("Temperature:", dht1.temperature(), "°C")
        print("Humidity:", dht1.humidity(), "%")

    except OSError as e:
        print("\nDHT22 SENSOR 1 ERROR:", e)

    # DHT22 SENSOR 2
    try:
        dht2.measure()

        print("\nDHT22 SENSOR 2")
        print("Temperature:", dht2.temperature(), "°C")
        print("Humidity:", dht2.humidity(), "%")

    except OSError as e:
        print("\nDHT22 SENSOR 2 ERROR:", e)

    # SOIL MOISTURE SENSOR 1
    try:
        moisture1 = soil1.read()

        print("\nSOIL MOISTURE SENSOR 1")
        print("Raw Reading:", moisture1)

    except Exception as e:
        print("SOIL SENSOR 1 ERROR:", e)

    # SOIL MOISTURE SENSOR 2
    try:
        moisture2 = soil2.read()

        print("\nSOIL MOISTURE SENSOR 2")
        print("Raw Reading:", moisture2)

    except Exception as e:
        print("SOIL SENSOR 2 ERROR:", e)

    print("\n=======================================")

    time.sleep(2.5)


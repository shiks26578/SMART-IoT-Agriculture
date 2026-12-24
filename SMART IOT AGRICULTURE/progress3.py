
import dht
import machine
import time

# Three DHT22 sensors
dht1 = dht.DHT22(machine.Pin(4))
dht2 = dht.DHT22(machine.Pin(5))
dht3 = dht.DHT22(machine.Pin(18))

# Three soil moisture sensors
soil1 = machine.ADC(machine.Pin(34))
soil2 = machine.ADC(machine.Pin(35))
soil3 = machine.ADC(machine.Pin(32))

for sensor in [soil1, soil2, soil3]:
    sensor.atten(machine.ADC.ATTN_11DB)

while True:
    print("\n===== SMART AGRICULTURE =====")

    for i, sensor in enumerate([dht1, dht2, dht3], 1):
        try:
            sensor.measure()
            print("\nDHT22", i)
            print("Temperature:", sensor.temperature(), "C")
            print("Humidity:", sensor.humidity(), "%")
        except OSError as e:
            print("DHT22", i, "Error:", e)

    for i, sensor in enumerate([soil1, soil2, soil3], 1):
        print("\nSoil Sensor", i, ":", sensor.read())

    print("=============================")
    time.sleep(2.5)
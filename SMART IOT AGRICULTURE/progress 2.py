
import dht
from machine import Pin
import time

# First DHT22
sensor1 = dht.DHT22(Pin(4))

# Second DHT22
sensor2 = dht.DHT22(Pin(5))

# Allow sensors to settle
time.sleep(2)

# Read sensor 1
sensor1.measure()
temp1 = sensor1.temperature()
hum1 = sensor1.humidity()

# Read sensor 2
sensor2.measure()
temp2 = sensor2.temperature()
hum2 = sensor2.humidity()

# Display results
print("===== DHT22 SENSOR 1 =====")
print("Temperature:", temp1, "C")
print("Humidity:", hum1, "%")

print("\n===== DHT22 SENSOR 2 =====")
print("Temperature:", temp2, "C")
print("Humidity:", hum2, "%")

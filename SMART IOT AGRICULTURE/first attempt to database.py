import dht
import machine
import network
import socket
import time
import ujson

# Your phone hotspot
WIFI_SSID = "TNM Mbeye"
WIFI_PASSWORD = "Shiku2004"

# Computer running receiver_server.py
SERVER_IP = "192.168.1.242"
SERVER_PORT = 8080

# Connected sensors for this test
dht_sensor = dht.DHT22(machine.Pin(4))

soil_sensor = machine.ADC(machine.Pin(34))
soil_sensor.atten(machine.ADC.ATTN_11DB)

def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)

    if wlan.isconnected():
        print("Wi-Fi already connected:", wlan.ifconfig()[0])
        return wlan

    print("Connecting to TNM Mbeye...")
    wlan.connect(WIFI_SSID, WIFI_PASSWORD)

    for _ in range(20):
        if wlan.isconnected():
            print("Wi-Fi connected:", wlan.ifconfig()[0])
            return wlan
        time.sleep(1)

    raise OSError("Wi-Fi did not connect. Check the hotspot and password.")

def send_readings(readings):
    body = ujson.dumps(readings)
    address = socket.getaddrinfo(SERVER_IP, SERVER_PORT)[0][-1]
    client = socket.socket()
    client.settimeout(6)

    try:
        client.connect(address)

        request = (
            "POST /readings HTTP/1.1\r\n"
            "Host: {}\r\n"
            "Content-Type: application/json\r\n"
            "Content-Length: {}\r\n"
            "Connection: close\r\n"
            "\r\n"
            "{}"
        ).format(SERVER_IP, len(body), body)

        client.write(request.encode())
        response = client.recv(512)
        status = response.split(b"\r\n", 1)[0]
        print("Receiver response:", status)

        if b"201 Created" in status:
            print("SUCCESS: this reading cycle was saved.")
        else:
            print("The receiver did not confirm saving.")

    finally:
        client.close()

# One row is saved. Sensors not connected in this test are left empty.
readings = {
    "dht1_temperature_c": None,
    "dht1_humidity_pct": None,
    "dht2_temperature_c": None,
    "dht2_humidity_pct": None,
    "dht3_temperature_c": None,
    "dht3_humidity_pct": None,
    "soil_gpio34_raw": None,
    "soil_gpio35_raw": None,
    "soil_gpio32_raw": None,
}

try:
    dht_sensor.measure()
    readings["dht1_temperature_c"] = dht_sensor.temperature()
    readings["dht1_humidity_pct"] = dht_sensor.humidity()

    print("DHT22 - GPIO 4")
    print("Temperature:", readings["dht1_temperature_c"], "C")
    print("Humidity:", readings["dht1_humidity_pct"], "%")
except Exception as error:
    print("DHT22 read error:", error)

try:
    readings["soil_gpio34_raw"] = soil_sensor.read()
    print("Soil sensor - GPIO 34 raw value:",
          readings["soil_gpio34_raw"])
except Exception as error:
    print("Soil sensor read error:", error)

try:
    connect_wifi()
    send_readings(readings)
except Exception as error:
    print("Connection or save error:", error)
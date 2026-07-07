from machine import Pin, PWM
import time
import dht, lcd, servo, rgb
from secrets import secrets
import network, json
from mqtt import MQTTClient
 
RED_PIN = 14
GREEN_PIN = 13
BLUE_PIN = 12
DHT_PIN = 15
SERVO_PIN = 10

# NETWORKING
WIFI_SSID = secrets["WIFI_SSID"]
WIFI_PW = secrets["WIFI_PW"]

MQTT_HOST = "test.mosquitto.org"
MQTT_PORT = 1883
MQTT_CLIENT_ID = "IoT Weather Station Vasilis"
TOPIC_DATA = b"robotonio/vasilicc/weather"
  
# Timings
MEASURE_S = 10


rgb.r = Pin(RED_PIN, Pin.OUT)
rgb.g = Pin(GREEN_PIN, Pin.OUT)
rgb.b = Pin(BLUE_PIN, Pin.OUT)
sensor = dht.DHT11(Pin(DHT_PIN))
servo.s = PWM(Pin(SERVO_PIN))
servo.s.freq(50)

comfort_index = ""

lcd.init()
lcd.puts("Robotonio IoT", 0)
lcd.puts("Starting...", 1)

time.sleep(1)

print(secrets["WIFI_SSID"])

# -----------------  WIFI  -----------------------
lcd.puts("Connecting WiFi...", 0)
lcd.puts("", 1)
print("Connecting to WiFI...")

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(WIFI_SSID, WIFI_PW)

while not wlan.isconnected():
    print("Waiting for WiFi...")
    time.sleep(1)

print("WiFi Connected! IP:", wlan.ifconfig()[0])
lcd.puts("WiFi Connected! IP:", 0)
lcd.puts(wlan.ifconfig()[0], 1)
time.sleep(1)
    
#---------------MQTT Connection (Adafruit I0)-------------------


lcd.puts("Connecting MQTT...", 0)
print("Please wait...")
print("Connecting to Adafruit IO...")

client = MQTTClient(
    client_id = MQTT_CLIENT_ID,
    server = MQTT_HOST,
    port = MQTT_PORT,
    keepalive = 60
    )

client.connect()

print("Connected to Adafruit IO")
print("--------------------")
lcd.puts("Adafruit IO OK!", 0)
lcd.puts("", 1)
time.sleep(1)

counter = 0

while True:
    counter += 1
    sensor.measure() # Εντολή που παίρνει τις τιμές
    temp = sensor.temperature() # Θερμοκρασία
    hum = sensor.humidity() # Υγρασία
   
    comfort_index = rgb.comfort_color(temp, hum)
    
    lcd.puts("Temp:{:.0f}C Hum:{:.0f}%".format(temp, hum), 0)
    lcd.puts("C.Index: {}".format(comfort_index), 1)

    servo.from_temp(temp)
    
    print("Temperature:", temp, "C")
    print("Humidity:", hum, "%")
    print("Comfort Index:", comfort_index)
    print("--------------------")
    
    # Send Data MQTT
    print("Sending data to MQTT...")
    json_data = json.dumps({
        "id" : counter,
        "temp" : temp,
        "hum" : hum,
        "comfort" : comfort_index
        })
    client.publish(TOPIC_DATA, json_data)
    print("Data sent!")
    print(json_data)
    print("--------------------")
    
    time.sleep(MEASURE_S)

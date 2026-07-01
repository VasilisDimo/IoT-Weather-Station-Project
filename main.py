import time
from machine import Pin, PWM
import dht
import lcd
import servo
import rgb

RED_PIN = 14
GREEN_PIN = 13
BLUE_PIN = 12
DHT_PIN = 15
SERVO_PIN = 10

# Timings
MEASURE_S = 20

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

while True:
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
    time.sleep(MEASURE_S)

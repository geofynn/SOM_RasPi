import paho.mqtt.client as mqtt_client
import time
import random

MQTT_PORT=1883
MQTT_ADDRESS="127.0.0.1"
MQTT_CLIENT_NAME="Test_PiPub"
MQTT_TOPIC="Gruppe/1/temperatur"

while True:
    #Hier steht die Nachricht
    text = "Random Value: " + str(random.randint(-20, 50))
    #Send Text to MQTT
    client = mqtt_client.Client(mqtt_client.CallbackAPIVersion.VERSION2,MQTT_CLIENT_NAME)
    client.connect(MQTT_ADDRESS, MQTT_PORT)
    client.publish(MQTT_TOPIC, text)
    time.sleep(3)
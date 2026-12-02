import json
import paho.mqtt.client as mqtt_client
import time
from datetime import datetime
import random

MQTT_PORT=1883
MQTT_ADDRESS="127.0.0.1"
MQTT_CLIENT_NAME="Test_PiPub"
MQTT_TOPIC="Gruppe/1/temperatur"

while True:
    #Hier steht die Nachricht
    wartezeit = 3 - (time.time() % 3) #Berechnet die Zeit bis zum nächsten Vielfachen von 3 Sekunden der aktuellen PC-Zeit
    time.sleep(wartezeit) # So kommen die Werte immer in einem Abstand von 3 Sekunden an auf einer geraden Sekunde

    text = {
        "temperatur": random.randint(-20, 50),
        "zeitstempel": time.time()
    }
    #Send Text to MQTT
    client = mqtt_client.Client(mqtt_client.CallbackAPIVersion.VERSION2,MQTT_CLIENT_NAME)
    client.connect(MQTT_ADDRESS, MQTT_PORT)
    client.publish(MQTT_TOPIC, json.dumps(text))
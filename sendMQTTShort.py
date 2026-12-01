from paho.mqtt import client as mqtt_client
from random import randint
#pip install paho-mqtt
MQTT_PORT=1883
MQTT_ADDRESS="127.0.0.1"
MQTT_CLIENT_NAME="Test_PiPub"
MQTT_TOPIC="Gruppe/1"

#Hier steht die Nachricht
text = "Random Value: " + str(randint(1, 100))

#Send Text to MQTT
client = mqtt_client.Client(mqtt_client.CallbackAPIVersion.VERSION2,MQTT_CLIENT_NAME)
client.connect(MQTT_ADDRESS, MQTT_PORT)
client.publish(MQTT_TOPIC, text)
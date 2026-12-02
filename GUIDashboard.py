# @Author: Fynn Barmwater
# Nach dem Klonen des Repositories muss zuerst das virtuelle Environment erstellt werden:
# python -m venv .venv
# Danach müssen die benötigten Pakete installiert werden:
# .venv\Scripts\python.exe -m pip install -r requirements.txt
# Starten durch Strg + Shift + P -> Python: Select Interpreter -> .venv\Scripts\python.exe
# Dann normal starten durch Strg + F5 oder F5 oder .\.venv\Scripts\python.exe GUIDashboard.py

from PySide6.QtCore import Qt, Signal, Slot
from PySide6.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget
from paho.mqtt import client as mqtt_client

BROKER_ADDRESS = "127.0.0.1"
PORT = 1883
TOPIC = "Gruppe/1/temperatur"

class Dashboard(QWidget):
    nachricht_empfangen = Signal(str)
    status_update = Signal(str)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("SOM - Sensor Dashboard")
        self.resize(400, 300)
        self.status = QLabel("Verbindung wird hergestellt...")
        self.messwert = QLabel("Messwert: -")
        self.messwert.setTextFormat(Qt.PlainText)
        self.messwert.setStyleSheet("font-size: 24px;")

        layout = QVBoxLayout(self)
        layout.addWidget(self.status)
        layout.addWidget(self.messwert)

        self.nachricht_empfangen.connect(self.update_messwert)
        self.status_update.connect(self.update_status)

        self.client = mqtt_client.Client(mqtt_client.CallbackAPIVersion.VERSION2, "Test_PiSub")
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.connect_async(BROKER_ADDRESS, PORT)
        self.client.loop_start()

    def on_connect(self, client, userdata, flags, reason_code, properties):
        if reason_code == 0:
            self.status_update.emit("Verbunden mit dem Broker")
            self.client.subscribe(TOPIC)
        else:
            self.status_update.emit(f"Verbindung fehlgeschlagen: {reason_code}")

    def on_message(self, client, userdata, msg):
        self.nachricht_empfangen.emit(msg.payload.decode())
        
    @Slot(str)
    def update_messwert(self, nachricht):
        self.messwert.setText(f"Messwert: {nachricht}")
    @Slot(str)
    def update_status(self, status):
        self.status.setText(status)

    def closeEvent(self, event):
        self.client.loop_stop()
        self.client.disconnect()
        super().closeEvent(event)


app = QApplication([])
fenster = Dashboard()
fenster.show()
app.exec()


        

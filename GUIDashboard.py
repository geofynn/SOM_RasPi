# @Author: Fynn Barmwater
# Nach dem Klonen des Repositories muss zuerst das virtuelle Environment erstellt werden:
# python -m venv .venv
# Danach müssen die benötigten Pakete installiert werden:
# .venv\Scripts\python.exe -m pip install -r requirements.txt
# Starten durch Strg + Shift + P -> Python: Select Interpreter -> .venv\Scripts\python.exe
# Dann normal starten durch Strg + F5 oder F5 oder .\.venv\Scripts\python.exe GUIDashboard.py

from PySide6.QtCore import Qt, Signal, Slot
from PySide6.QtWidgets import QApplication, QHBoxLayout, QLabel, QVBoxLayout, QWidget
import pyqtgraph as pg
from paho.mqtt import client as mqtt_client
import json
from datetime import datetime

BROKER_ADDRESS = "127.0.0.1"
PORT = 1883
TOPIC = "Gruppe/1/temperatur"

# Ändert die Achsenbeschriftung der x-Achse in Uhrzeit
class UhrzeitAchse(pg.AxisItem):
    def tickStrings(self, values, scale, spacing):
        return [
            datetime.fromtimestamp(wert).strftime("%H:%M:%S")
            for wert in values
        ]

class Dashboard(QWidget):
    nachricht_empfangen = Signal(str)
    status_update = Signal(str)

    def __init__(self):
        super().__init__()
        #Hier wird das Dashboard und die Widgets erstellt
        self.setWindowTitle("SOM - Sensor Dashboard")
        self.resize(400, 300)
        self.status = QLabel("Verbindung wird hergestellt...")
        self.messwert = QLabel("Messwert: -")
        self.messwert.setTextFormat(Qt.PlainText)
        self.messwert.setStyleSheet("font-size: 24px;")
        self.messwerte = []
        self.zeitstempel = []

        self.durchschnitt = QLabel("Durchschnitt: -")

        # Hier wird das Diagramm erstellt und die Achsenbeschriftungen gesetzt
        zeitachse = UhrzeitAchse(orientation="bottom")
        zeitachse.setTickSpacing(levels=[(3, 0)])
        self.messwertgraph = pg.PlotWidget(axisItems={"bottom": zeitachse})
        self.messwertgraph.setBackground('w')
        self.messwertgraph.setLabel('left', 'Temperatur [°C]')
        self.messwertgraph.setLabel('bottom', 'Uhrzeit')
        self.messwertgraph.showGrid(x=True, y=True, alpha=0.3)
        self.messwertgraph.plot(self.zeitstempel, self.messwerte, pen=pg.mkPen("c", width=2), symbol="o")
        
        #Ab hier wird das Layout erstellt und die Widgets hinzugefügt
        layout = QVBoxLayout(self)
        layout.addWidget(self.status)
        layout.addWidget(self.messwert)
        h1_box = QHBoxLayout(self)
        h1_box.addWidget(self.messwertgraph)
        h1_box.addWidget(self.durchschnitt)

        layout.addLayout(h1_box)

        #Hier werden die Signale mit den Slots verbunden
        self.nachricht_empfangen.connect(self.update_messwert)
        self.nachricht_empfangen.connect(self.update_average)
        self.status_update.connect(self.update_status)

        #Hier wird der MQTT-Client erstellt und die Verbindung zum Broker hergestellt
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
    # Hier werden die Slots definiert, die die empfangenen Nachrichten und Statusupdates verarbeiten
    # Ein Slot ist eine Methode, die aufgerufen wird, wenn ein Signal gesendet wird. In diesem Fall werden die empfangenen Nachrichten und Statusupdates an die entsprechenden Labels im Dashboard weitergeleitet.

    def update_average(self):
        if self.messwerte:
            self.durchschnitt.setText(f"Durchschnitt: {sum(self.messwerte) / len(self.messwerte):.2f}")
        else:
            self.durchschnitt.setText("Durchschnitt: -")
    @Slot(str)
    def update_messwert(self, nachricht):
        data = json.loads(nachricht)
        self.messwerte.append(data["temperatur"])
        self.zeitstempel.append(data["zeitstempel"])
        self.messwert.setText(f"Messwert: {data['temperatur']}")
        self.messwertgraph.plot(self.zeitstempel, self.messwerte, pen=pg.mkPen("c", width=2), symbol="o")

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


        

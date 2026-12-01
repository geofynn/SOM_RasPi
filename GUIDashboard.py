# @Author: Fynn Barmwater
# Nach dem Klonen des Repositories muss zuerst das virtuelle Environment erstellt werden:
# python -m venv .venv
# Danach müssen die benötigten Pakete installiert werden:
# .venv\Scripts\python.exe -m pip install -r requirements.txt

# Starten durch Strg + Shift + P -> Python: Select Interpreter -> .venv\Scripts\python.exe
# Dann normal starten durch Strg + F5 oder F5 oder .\.venv\Scripts\python.exe GUIDashboard.py


from PySide6.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget

app = QApplication([])

fenster = QWidget()
fenster.setWindowTitle("SOM – MQTT-Dashboard")
fenster.resize(420, 180)

layout = QVBoxLayout(fenster)
layout.addWidget(QLabel("Topic: som/test"))

messwert = QLabel("Warte auf Messwert …")
messwert.setStyleSheet("font-size: 24px;")
layout.addWidget(messwert)

fenster.show()
app.exec()
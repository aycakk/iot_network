import paho.mqtt.client as mqtt
import time

BROKER = "test.mosquitto.org"
TOPIC = "iot/finalproject/ayca"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1)

client.connect(BROKER, 1883, 60)

for i in range(5):
    message = "device_id=sensor_1 temperature=25 humidity=60"

    client.publish(TOPIC, message)

    print("[SENT]", message)

    time.sleep(1)

client.disconnect()

import paho.mqtt.client as mqtt

BROKER = "test.mosquitto.org"
TOPIC = "iot/finalproject/ayca"

def on_message(client, userdata, msg):
    print("[RECEIVED]", msg.payload.decode())

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1)

client.on_message = on_message

client.connect(BROKER, 1883, 60)

client.subscribe(TOPIC)

print("[MQTT SUBSCRIBER] Waiting for messages...")

client.loop_forever()
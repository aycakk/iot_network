import socket
import time

HOST = "127.0.0.1"
PORT = 8888

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))

for i in range(5):
    message = f"device_id=sensor_1,temp=25,humidity=60"

    client.send(message.encode())

    print("Sent:", message)

    time.sleep(1)

client.close()
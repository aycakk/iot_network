import socket

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

message = "device_id=sensor_1,temp=25,humidity=60"

client.sendto(message.encode(), (HOST, PORT))

print("Message sent")
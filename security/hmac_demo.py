import hmac
import hashlib

secret_key = b"iot_secret"

message = b"device_id=sensor_1 temperature=25 humidity=60"

signature = hmac.new(
    secret_key,
    message,
    hashlib.sha256
).hexdigest()

print("Original Message:")
print(message.decode())

print("\nGenerated HMAC:")
print(signature)

verification = hmac.new(
    secret_key,
    message,
    hashlib.sha256
).hexdigest()

if signature == verification:

    print("\nVerification: VALID")

else:

    print("\nVerification: INVALID")
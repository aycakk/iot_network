import random

for i in range(1, 21):

    message = f"packet_{i}"

    if random.random() < 0.3:

        print("[DROPPED]", message)

    else:

        print("[RECEIVED]", message)
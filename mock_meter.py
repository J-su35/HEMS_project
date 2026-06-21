import random
import time
import json
import paho.mqtt.publish as publish

while True:
    # publish.single(
    #     "hems/meter1",
    #     f'{{"voltage":{220+random.randint(-5,5)},"current":{random.uniform(1,10):.2f}}}',
    #     hostname="localhost"
    # )

    voltage = round(random.uniform(220, 235), 2)
    current = round(random.uniform(1, 10), 2)
    power = round(voltage * current, 2)

    payload = {
        "voltage": voltage,
        "current": current,
        "power": power
    }

    publish.single(
        topic="hems/meter1",
        payload=json.dumps(payload),
        hostname="localhost",
        port=1883
    )

    print(payload)

    time.sleep(5)
import time
import json
import paho.mqtt.client as mqtt

# 1. Setup MQTT Client (Compatible with both Paho v1.x and v2.x)
client = mqtt.Client() 
client.connect("localhost", 1883, 60)
client.loop_start()

# The topic path matching your gateway
topic = "spBv1.0/Manufacturing/DDATA/Assembly/Press_Station_1"

cycle = 0

try:
    while True:
        # The JSON structure your gateway will parse
        payload = {
            "timestamp": int(time.time() * 1000),
            "metrics": [
                {"name": "Motor_Temperature", "value": round(70.66 + (cycle * 0.05), 2)},
                {"name": "Cycle_Count", "value": cycle},
                {"name": "System_Status", "value": "Running"}
            ]
        }
        
        # Convert dictionary to JSON string and publish
        json_string = json.dumps(payload)
        client.publish(topic, json_string, qos=0, retain=False)
        
        print(f"Published payload: {json_string}")
        
        cycle += 1
        time.sleep(2)

except KeyboardInterrupt:
    print("Stopping simulator...")
    client.loop_stop()
    client.disconnect()
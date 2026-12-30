import requests
import os
import random
from datetime import datetime, timezone

API_URL = os.getenv("API_URL", "http://localhost:8000/api/events")
ANOMALY_PROBABILITY = float(os.getenv("ANOMALY_PROBABILITY", 0.2))

SENSOR_CONFIGS = {
    "temperature":
    {
        "sensor_id": "sensor-temp-01",
        "unit": "celsius",
        "normal_range": (0.0,26.0),
        "anomaly_ranges": [(-50.0, -0.01), (26.01,50.0)]
    },
    "humidity":
    {
        "sensor_id": "sensor-hum-01",
        "unit": "%",
        "normal_range": (40.0, 60.0),
        "anomaly_ranges": [(0.0, 39.9), (60.01, 100.0)]
    },
    "air_quality":
    {
        "sensor_id" : "sensor-air-01",
        "unit": "ppm",
        "normal_range": (400.0, 1000.0),
        "anomaly_ranges": [(0.0, 399.9), (1000.01, 5000.0)]
    }
}

def generate_event():
    sensor_type = random.choice(list(SENSOR_CONFIGS.keys()))
    config = SENSOR_CONFIGS[sensor_type]

    is_anomaly = random.random() < ANOMALY_PROBABILITY
    if is_anomaly:
        low, high = random.choice(config["anomaly_ranges"])
    else :
        low, high = config["normal_range"]

    return {
        "sensor_id": config["sensor_id"],
        "type": sensor_type,
        "value" : round(random.uniform(low, high), 2),
        "unit": config["unit"],
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

event = generate_event()
response = requests.post(API_URL, json=event)



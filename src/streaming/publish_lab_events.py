import json
import random
import time
from datetime import datetime, timedelta, timezone

from google.cloud import pubsub_v1

PROJECT_ID = "calcium-petal-500016-c8"
TOPIC_ID = "lab-result-events"

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)

TEST_NAMES = [
    "Complete Blood Count",
    "Blood Glucose",
    "Lipid Panel",
    "Liver Function Test",
    "Kidney Function Test",
    "Troponin",
    "Hemoglobin A1C",
]

RESULT_STATUSES = ["NORMAL", "HIGH", "LOW", "CRITICAL"]


def generate_event(event_id: int) -> dict:
    ordered_at = datetime.now(timezone.utc) - timedelta(minutes=random.randint(10, 180))
    resulted_at = ordered_at + timedelta(minutes=random.randint(5, 120))

    return {
        "lab_result_id": f"RTLR{event_id:06d}",
        "lab_order_id": f"RTLO{event_id:06d}",
        "encounter_id": f"E{random.randint(1, 3000):06d}",
        "patient_id": f"P{random.randint(1, 1000):05d}",
        "test_name": random.choice(TEST_NAMES),
        "ordered_at": ordered_at.isoformat(),
        "resulted_at": resulted_at.isoformat(),
        "result_value": round(random.uniform(10, 250), 2),
        "result_status": random.choice(RESULT_STATUSES),
        "event_timestamp": datetime.now(timezone.utc).isoformat(),
    }


def publish_event(event: dict) -> None:
    message = json.dumps(event).encode("utf-8")
    future = publisher.publish(topic_path, message)
    print(f"Published message_id={future.result()} event={event}")


def main():
    for i in range(1, 51):
        event = generate_event(i)
        publish_event(event)
        time.sleep(1)


if __name__ == "__main__":
    main()
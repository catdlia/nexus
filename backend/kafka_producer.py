import json
import logging
import os
from confluent_kafka import Producer

# Setup basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Kafka configuration
conf = {
    'bootstrap.servers': os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092'),
    'client.id': 'nexus-orchestrator'
}

# Initialize producer
try:
    producer = Producer(conf)
except Exception as e:
    logger.error(f"Failed to initialize Kafka producer: {e}")
    producer = None

def delivery_report(err, msg):
    if err is not None:
        logger.error(f"Message delivery failed: {err}")
    else:
        logger.info(f"Message delivered to {msg.topic()} [{msg.partition()}]")

def emit_event(event_type: str, node_id: str, content: any = None, job_id: str = "system"):
    if producer is None:
        logger.warning(f"Kafka producer not initialized. Skipping event: {event_type} for {node_id}")
        return

    payload = {
        "type": event_type,
        "node_id": node_id,
        "job_id": job_id,
        "content": content,
        "timestamp": os.getenv("TIMESTAMP_MOCK", str(os.times())) # Simplified
    }
    
    try:
        producer.produce(
            'nexus_events', 
            key=job_id, 
            value=json.dumps(payload), 
            callback=delivery_report
        )
        producer.flush()
    except Exception as e:
        logger.error(f"Error emitting Kafka event: {e}")

import json
import logging
import os
from confluent_kafka import Producer

# Setup basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Kafka configuration
kafka_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
conf = {
    'bootstrap.servers': kafka_servers,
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

def emit_event(event_type: str, agent_id: str):
    if producer is None:
        logger.warning(f"Kafka producer not initialized. Skipping event: {event_type} for {agent_id}")
        return

    payload = {
        "event": event_type,
        "agent_id": agent_id
    }
    
    try:
        producer.produce(
            'agent_events', 
            key=agent_id, 
            value=json.dumps(payload), 
            callback=delivery_report
        )
        producer.flush()
    except Exception as e:
        logger.error(f"Error emitting Kafka event: {e}")

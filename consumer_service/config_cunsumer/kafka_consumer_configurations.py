import json
import os

from kafka import KafkaConsumer

class KafkaConsumerConfigurations:
    def __init__(self):
        pass

    def config_consumer(self, topic, group_id):
        consumer = KafkaConsumer(
            topic,
            bootstrap_servers=os.getenv("KAFKA_BROKER", "kafka_service:9092"),
            auto_offset_reset='earliest',
            group_id=group_id,
            enable_auto_commit=True,
            value_deserializer=lambda v: json.loads(v.decode('utf-8')),
            consumer_timeout_ms=10000
        )
        return consumer

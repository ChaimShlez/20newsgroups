import os
from config_producer.kafka_producer_configurations import KafkaProducerConfigurations

class InterestingProducer:

    def __init__(self):
        self.config = KafkaProducerConfigurations()
        self.topic = os.getenv("topic", "interesting")
        self.group_id = os.getenv("group_id", "interesting_id")



    def publish_message(self,topic, message):
        self.config.producer.send(topic, message)

    def run_producer(self,topic,data):

            self.publish_message(topic,data)
            self.config.producer.flush()




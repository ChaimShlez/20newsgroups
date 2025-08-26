import os
from datetime import datetime

import pymongo

from config_cunsumer.kafka_consumer_configurations import KafkaConsumerConfigurations




class InsertToData:
    def __init__(self):
        self.mongo_user = os.getenv("MONGODB_USER", "admin")
        self.mongo_password = os.getenv("MONGODB_PASSWORD", "secretpassword")
        self.mongo_db = os.getenv("MONGODB_DATABASE", "mydb")
        self.collection_name = os.getenv("MONGODB_COLLECTION", "interesting")

        self.client = pymongo.MongoClient(
            f"mongodb://{self.mongo_user}:{self.mongo_password}@mongodb:27017/"
        )

        self.topic = os.getenv("TOPIC", "interesting")
        self.group_id = os.getenv("GROUP_ID", "interesting_id")
        self.db = self.client[self.mongo_db]
        self.consumer = KafkaConsumerConfigurations().config_consumer(
            self.topic, self.group_id
        )

    def get_data(self):
        collection = self.db[self.collection_name]
        return list(collection.find({}, {"_id": 0}))


    def consume_messages(self):

        collection = self.db[self.collection_name]

        for message in self.consumer:


            collection.insert_one({
                "text": message.value,
                "timestamp": datetime.now()
            })
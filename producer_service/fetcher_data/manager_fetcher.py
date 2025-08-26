from fetcher_data.fetcher import Fetcher
from producer import InterestingProducer


class ManagerFetcher:
    def __init__(self):
        self.fetcher=Fetcher()
        self.interesting=None
        self.not_interesting=None
        self.interestingProducer=InterestingProducer()




    def run_fetcher(self):
        self.interesting=self.fetcher.get_interesting()
        self.not_interesting=self.fetcher.get_not_interesting()



    def send_data(self):
        for text in self.interesting:
            self.interestingProducer.run_producer("interesting", text)
        for text in self.not_interesting:
            self.interestingProducer.run_producer("not_interesting", text)
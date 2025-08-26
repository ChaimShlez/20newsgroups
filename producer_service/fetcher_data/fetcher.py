from sklearn.datasets import fetch_20newsgroups

class Fetcher:
    def __init__(self):
        self.interesting_cats = [
            'alt.atheism',
            'comp.graphics',
            'comp.os.ms-windows.misc',
            'comp.sys.ibm.pc.hardware',
            'comp.sys.mac.hardware',
            'comp.windows.x',
            'misc.forsale',
            'rec.autos',
            'rec.motorcycles',
            'rec.sport.baseball'
        ]

        self.not_interesting_cats = [
            'rec.sport.hockey',
            'sci.crypt',
            'sci.electronics',
            'sci.med',
            'sci.space',
            'soc.religion.christian',
            'talk.politics.guns',
            'talk.politics.mideast',
            'talk.politics.misc',
            'talk.religion.misc'
        ]


        self.newsgroups_interesting = fetch_20newsgroups(
            subset='all', categories=self.interesting_cats
        )
        self.newsgroups_not_interesting = fetch_20newsgroups(
            subset='all', categories=self.not_interesting_cats
        )


        self.index_interesting = 0
        self.index_not_interesting = 0
        self.batch_size = 10

    def get_interesting(self):
        start = self.index_interesting
        end = start + self.batch_size
        self.index_interesting = end
        return self.newsgroups_interesting.data[start:end]

    def get_not_interesting(self):
        start = self.index_not_interesting
        end = start + self.batch_size
        self.index_not_interesting = end
        return self.newsgroups_not_interesting.data[start:end]

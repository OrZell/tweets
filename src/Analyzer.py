import pandas as pd

class Analyzer:

    def __init__(self):
        self.DataFrame = None
        self.DataFrame_unique_0 = None
        self.DataFrame_unique_1 = None
        self.DataFrame_unique_undefined = None

        self.How_Many_Tweets_Per_Unique = None



    def load_dataframe(self, dataframe:pd.DataFrame):
        self.DataFrame = dataframe

    def load_subtables(self):
        dataframe = self.DataFrame
        self.DataFrame_unique_1 = dataframe[dataframe['Biased'] == 1]
        self.DataFrame_unique_0 = dataframe[dataframe['Biased'] == 0]
        self.DataFrame_unique_undefined = dataframe[dataframe['Biased'] != 0 and dataframe['Biased'] != 1]

    def analyze_by_category(self):
        dataframe = self.DataFrame

        uniques = dataframe['Biased'].unique()
        how_many_tweets_per_unique = {}

        for unique in uniques:
            how_many_tweets_per_unique[unique] = dataframe[dataframe['Biased'] == unique].shape[0]

        how_many_tweets_per_unique['total'] = dataframe.shape[0]
        self.How_Many_Tweets_Per_Unique = how_many_tweets_per_unique

    def calculate_mean_of_words(self):
        dataframe = self.DataFrame

        uniques = dataframe['Biased'].unique()

        mean_per_unique = {}

        for unique in uniques:
            mask = dataframe['Biased'] == unique
            mean_per_unique[unique] = self.calculate_mean(dataframe[mask])

        mean_per_unique['total'] = self.calculate_mean(dataframe)

    @staticmethod
    def calculate_mean(dataframe:pd.DataFrame):
        
        tweets = dataframe['Text'].tolist()

        tweets = [x.replace(',', ' ').replace('.', ' ').replace("'", '').split(' ') for x in tweets]

        len_of_the_words = 0
        for tweet in tweets:
            len_of_the_words += len(tweet)

        return len_of_the_words / len(tweets)


    def most_three_tweets(self):
        dataframe = self.DataFrame

        uniques = dataframe['Biased'].unique()

        mean_per_unique = {}

        for unique in uniques:
            mask = dataframe['Biased'] == unique
            mean_per_unique[unique] = self.three_most_len(dataframe[mask])

        mean_per_unique['total'] = self.three_most_len(dataframe)


    @staticmethod
    def three_most_len(dataframe:pd.DataFrame):
        return dataframe.sort_values(by='len').head(3)


    def ten_most_shown_words(self):
        dataframe = self.DataFrame

        text = dataframe['Text'].tolist()

        text = [x.split(' ') for x in text]

        text_as_string = []

        words_and_counts = {}

        for i in range(len(text)):
            text_as_string += text[i]

        for i in text_as_string:
            if i in words_and_counts:
                words_and_counts[i] += 1
            else:
                words_and_counts[i] = 1

        sorted_words_and_counts = sorted(words_and_counts.items(), key=lambda x: x[1], reverse=True)
        ten_most_words = sorted_words_and_counts[:10]
        return ten_most_words


import json
from turtledemo.paint import switchupdown

import pandas as pd

class Analyzer:

    def __init__(self):
        self.DataFrame = None
        self.DataFrame_unique_0 = None
        self.DataFrame_unique_1 = None
        self.DataFrame_unique_undefined = None

        self.Uniques = None

        self.result = {}


    def load_dataframe(self, dataframe:pd.DataFrame):
        self.DataFrame = dataframe

    def names_of_uniques(self, unique):
        if unique == 1:
            return 'antisemitic'
        elif unique == 0:
            return 'non_antisemitic'
        else:
            return 'unspecified'

    def load_subtables(self):
        dataframe = self.DataFrame
        self.DataFrame_unique_1 = dataframe[dataframe['Biased'] == 1]
        self.DataFrame_unique_0 = dataframe[dataframe['Biased'] == 0]
        self.DataFrame_unique_undefined = dataframe[dataframe['Biased'] != 0 and dataframe['Biased'] != 1]

    def analyze_by_category(self):
        dataframe = self.DataFrame
        how_many_tweets_per_unique = {}

        uniques = dataframe['Biased'].unique()
        self.Uniques = uniques

        for unique in uniques:
            how_many_tweets_per_unique[self.names_of_uniques(unique)] = dataframe[dataframe['Biased'] == unique].shape[0]

        how_many_tweets_per_unique['total'] = dataframe.shape[0]
        self.result['total_tweets'] = how_many_tweets_per_unique

    def calculate_mean_of_words(self):
        dataframe = self.DataFrame
        uniques = self.Uniques

        mean_per_unique = {}

        for unique in uniques:
            mask = dataframe['Biased'] == unique
            mean_per_unique[self.names_of_uniques(unique)] = self.calculate_mean(dataframe[mask])

        mean_per_unique['total'] = self.calculate_mean(dataframe)

        self.result['average_length'] = mean_per_unique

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
        uniques = self.Uniques

        three_per_unique = {}

        for unique in uniques:
            mask = dataframe['Biased'] == unique
            three_per_unique[self.names_of_uniques(unique)] = self.three_most_len(dataframe[mask])

        three_per_unique['total'] = self.three_most_len(dataframe)

        self.result['average_length'] = three_per_unique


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

        sorted_words_and_counts = sorted(words_and_counts.items(), key=lambda x: x[1], reverse=True)[:10]
        ten_most_words = [x[0] for x in sorted_words_and_counts]

        self.result['common_words'] = ten_most_words


    def uppers(self):

        dataframe = self.DataFrame
        uppers_per_unique = {}

        uniques = self.Uniques

        for unique in uniques:
            mask = dataframe['Biased'] == unique
            uppers_per_unique[self.names_of_uniques(unique)] = self.calculate_uppercase(dataframe[mask])

        uppers_per_unique['total'] = self.calculate_uppercase(dataframe)

        self.result['uppercase_words'] = uppers_per_unique

    @staticmethod
    def calculate_uppercase(dataframe:pd.DataFrame):

        texts = dataframe['Text'].tolist()

        texts = [x.split() for x in texts]

        all_words = []

        for i in texts:
            all_words += i

        true_or_false_for_pairing = [x == x.upper() for x in all_words]

        return true_or_false_for_pairing.count(True)

    def save_as_json(self):
        with open('../results/result.json', 'w') as file:
            file.write(json.dumps(self.result, indent=4))
            file.close()

import pandas as pd

class Cleaner:

    def __init__(self):
        self.DataFrame = None

    def load_dataframe(self, dataframe:pd.DataFrame):
        self.DataFrame = dataframe

    def drop_unnecessary_columns(self):
        self.DataFrame.drop(columns=['TweetID', 'Username', 'CreateDate', 'Keyword', 'len'], inplace=True)

    def remove_signs(self):

        signs = ['.', ',', '!', '?', ';', ':', '"', "'", '(', ')','-','_']

        dataframe = self.DataFrame

        for i in signs:
            dataframe['Text'] = dataframe['Text'].apply(lambda x : x.replace(i, ''))

        self.DataFrame = dataframe

    def convert_to_lower(self):
        dataframe = self.DataFrame

        dataframe['Text'] = dataframe['Text'].apply(lambda x : x.lower())

        self.DataFrame = dataframe

    def drop_unspecified(self):

        dataframe = self.DataFrame

        try:
            mask = dataframe['Biased'] != 1 and dataframe['Biased'] != 0
        except:
            mask = [False for i in range(len(dataframe))]

        indexs = dataframe[mask].index.tolist()

        self.DataFrame = dataframe.drop(index=indexs)

    def save_to_file(self):
        with open('../results/tweets_dataset_cleaned.csv', 'w') as fil:
            self.DataFrame.to_csv('../results/tweets_dataset_cleaned.csv')


import pandas as pd

class Cleaner:

    def __init__(self):
        self.DataFrame = None

    def load_dataframe(self, dataframe:pd.DataFrame):
        self.DataFrame = dataframe

    def drop_unnecessary_columns(self):
        self.DataFrame.drop(columns=['Username', 'CreateDate', 'Keyword'], inplace=True)
from Loader import Loader
from Analyzer import Analyzer
from Cleaner import Cleaner

class Manager:

    def __init__(self):
        self.Loader = Loader()
        self.DataFrame = None
        self.Analyzer = None
        # self.Cleaner = None

    def load_file(self):
        self.Loader.load_from_path('../data/tweets_dataset.csv')
        self.DataFrame = self.Loader.get_the_dataframe()

    def analyze_the_dataframe(self):
        self.Analyzer = Analyzer()
        self.Analyzer.load_dataframe(self.DataFrame)
        self.Analyzer.tweets_by_category()
        self.Analyzer.calculate_mean_of_words()
        self.Analyzer.most_three_largest_tweets()
        self.Analyzer.ten_most_shown_words()
        self.Analyzer.how_many_uppers_words()

    def save_the_result_as_json(self):
        self.Analyzer.save_as_json()

    def clean_the_data(self):
        self.Cleaner = Cleaner()
        self.Cleaner.load_dataframe(self.DataFrame)
        self.Cleaner.drop_unnecessary_columns()
        self.Cleaner.remove_signs()
        self.Cleaner.convert_to_lower()
        self.Cleaner.drop_unspecified()

    def save_cleaned_data_as_csv(self):
        self.Cleaner.save_to_file()

    def run(self):
        self.load_file()
        self.analyze_the_dataframe()
        self.save_the_result_as_json()
        self.clean_the_data()
        self.save_cleaned_data_as_csv()



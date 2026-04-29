class NumberClassifier:
    def __init__(self, source_file):
        self.source_file = source_file

    def classify_even_odd(self, even_filename, odd_filename):
        """Reads integers and writes them to respective even or odd files."""
        try:
            with open(self.source_file, 'r') as input_file, \
                    open(even_filename, 'w') as even_file, \
                    open(odd_filename, 'w') as odd_file:
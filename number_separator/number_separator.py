class NumberClassifier:
    def __init__(self, source_file):
        self.source_file = source_file

    def classify_even_odd(self, even_filename, odd_filename):
        """Reads integers and writes them to respective even or odd files."""
        try:
            with open(self.source_file, 'r') as input_file, \
                 open(even_filename, 'w') as even_file, \
                 open(odd_filename, 'w') as odd_file:

                for line in input_file:
                    clean_line = line.strip()
                    if clean_line:
                        number = int(clean_line)
                        if number % 2 == 0:
                            even_file.write(f"{number}\n")
                        else:
                             odd_file.write(f"{number}\n")

            print(f"Classification complete. Check {even_filename} and {odd_filename}.")

        except FileNotFoundError:
            print(f"Error: The file '{self.source_file}' was not found.")
        except ValueError:
            print("Error: File contains non-integer data.")
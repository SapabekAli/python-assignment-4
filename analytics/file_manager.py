import os

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        if not os.path.exists(self.filename):
            raise FileNotFoundError(f"Critical Error: File {self.filename} not found.")
        print(f"File {self.filename} found")

    def create_output_folder(self):
        if not os.path.exists('output'):
            os.makedirs('output')
            print("Folder output was created.")
        else:
            print("Output folder already exists.")
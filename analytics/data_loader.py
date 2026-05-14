import csv

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        try:
            with open(self.filename, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                valid_rows = filter(lambda row: row.get('country') and str(row.get('country')).strip() != '', reader)
                self.students = list(valid_rows)
        except Exception as e:
            print(f"Error loading data: {e}")

    def preview(self):
        print(f"Records uploaded: {len(self.students)}")
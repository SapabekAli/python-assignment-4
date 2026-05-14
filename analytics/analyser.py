from collections import Counter

class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class CountryAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        countries = [student.get('country', 'Unknown') for student in self.students]
        counts = Counter(countries)


        self.result["total_students"] = len(self.students)
        self.result["total_countries"] = len(counts)
        self.result["top_3"] = counts.most_common(3)
        self.result["all_countries"] = dict(counts)

    def print_results(self):
        print("COUNTRY ANALYSIS REPORT")
        print("============")
        super().print_results()
        print("=============")

    def __str__(self):
        return f"CountryAnalyser: Country Analysis, {len(self.students)} students"
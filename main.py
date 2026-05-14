import sys
from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import DataAnalyser, CountryAnalyser


def main():
    fm = FileManager('students.csv')
    try:
        fm.check_file()
    except FileNotFoundError as e:
        print(e)
        sys.exit(1)

    fm.create_output_folder()

    dl = DataLoader('students.csv')
    dl.load()
    dl.preview()

    analysers = [DataAnalyser(dl.students), CountryAnalyser(dl.students)]

    print('\nRunning all analysers:')
    for a in analysers:
        print(a)
        a.analyse()
        a.print_results()

    print('\n--- Generating final report ---')
    saver = ResultSaver(analysers[1].result, 'output/result.json')
    report = Report(analysers[1], saver)
    report.generate()


if __name__ == '__main__':
    main()
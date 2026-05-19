import os

print(f'Текущая папка: {os.getcwd()}')
print(os.listdir())

from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import CountryAnalyser, TopCountryAnalyser


fm = FileManager('students.csv')
if not fm.check_file():
    print('stopping program')
    exit()

fm.create_output_folder()

dl = DataLoader('students.csv')
dl.load()
dl.preview()

#Task 5 Practice 7 — полиморфизм
print('-' * 30)
print('Running all analysers:')
print('-' * 30)

analysers = [
    CountryAnalyser(dl.students),
    TopCountryAnalyser(dl.students, top_n=5),
]

for a in analysers:
    print(a)
    a.analyse()
    a.print_results()

# Task 4  Practice 7 Report 
print('-' * 30)
saver = ResultSaver(analysers[0].result, 'output/result.json')
report = Report(analysers[0], saver)
report.generate()

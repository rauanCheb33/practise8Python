import csv


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print('loading data...')
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    self.students.append(row)
            print(f'data loaded successfully: {len(self.students)} students')
        except FileNotFoundError:
            print(f'Error: File {self.filename} not found. Please check the filename')
        except Exception as e:
            print(f'Error: {e}')
        return self.students

    def preview(self, n=5):
        print(f'first {n} rows:')
        print('-' * 50)
        for student in self.students[:n]:
            print(
                f"{student['student_id']} | "
                f"{student['age']} | "
                f"{student['gender']} | "
                f"{student['country']} | "
                f"GPA: {student['GPA']}"
            )
        print('-' * 50)

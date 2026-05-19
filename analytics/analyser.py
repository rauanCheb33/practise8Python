class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print('Not implemented — use a child class')

    def print_results(self):
        for key, value in self.result.items():
            print(f'{key}: {value}')

    def __str__(self):
        return f'DataAnalyser: base class, {len(self.students)} students'


class CountryAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        data = {}
        for student in self.students:
            try:
                country = student['country']
                if country in data:
                    data[country] += 1
                else:
                    data[country] = 1
            except (KeyError, ValueError):
                print(f"Warning: could not read country for student "
                      f"{student.get('student_id', '?')} — skipping row.")
                continue

        top_3 = sorted(data.items(), key=lambda x: x[1], reverse=True)[:3]

        self.result = {
            'total_students': len(self.students),
            'total_countries': len(data),
            'top_3': top_3,
            'all_countries': data,
        }
        return self.result

    def print_results(self):
        print('=' * 30)
        print('COUNTRY ANALYSIS REPORT')
        print('=' * 30)
        super().print_results()
        print('=' * 30)

    def __str__(self):
        return f'CountryAnalyser: Country Analysis, {len(self.students)} students'



class TopCountryAnalyser(DataAnalyser):
    def __init__(self, students, top_n=5):
        super().__init__(students)
        self.top_n = top_n

    def analyse(self):
        data = {}
        for student in self.students:
            try:
                country = student['country']
                data[country] = data.get(country, 0) + 1
            except KeyError:
                continue

        top_n_list = sorted(data.items(), key=lambda x: x[1], reverse=True)[:self.top_n]

        if top_n_list:
            leader = top_n_list[0]
            top_n_sum = sum(count for _, count in top_n_list)
        else:
            leader = ('—', 0)
            top_n_sum = 0

        self.result = {
            'total_students': len(self.students),
            'leader_country': f'{leader[0]} ({leader[1]} students)',
            f'top_{self.top_n}_total': top_n_sum,
            f'top_{self.top_n}_list': top_n_list,
        }
        return self.result

    def print_results(self):
        print('=' * 30)
        print(f'TOP-{self.top_n} COUNTRIES REPORT')
        print('=' * 30)
        super().print_results()
        print('=' * 30)

    def __str__(self):
        return f'TopCountryAnalyser: Top-{self.top_n} Countries, {len(self.students)} students'

import json


class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            result_to_save = {}
            for key, value in self.result.items():
                if isinstance(value, list) and value and isinstance(value[0], tuple):
                    result_to_save[key] = [
                        {'country': c, 'count': n} for c, n in value
                    ]
                else:
                    result_to_save[key] = value

            with open(self.output_path, 'w', encoding='utf-8') as f:
                json.dump(result_to_save, f, indent=4)
            print(f'Result saved to {self.output_path}')
        except Exception as e:
            print(f'error saving file: {e}')

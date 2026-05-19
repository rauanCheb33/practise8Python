import os


class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print('checking file ...')
        if os.path.exists(self.filename):
            print(f'file found: {self.filename}')
            return True
        else:
            print(f'Error: {self.filename} not found. Please download the file from LMS')
            return False

    def create_output_folder(self, folder='output'):
        print('checking output folder...')
        if os.path.exists(folder):
            print(f'output folder already exists: {folder}/')
        else:
            os.makedirs(folder)
            print(f'output folder created: {folder}/')

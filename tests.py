import unittest
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

class TestGetFilesInfo(unittest.TestCase):
    def setUp(self):
        self.get_files_info = get_files_info
        self.get_file_content = get_file_content
        self.write_file = write_file
        self.run_python_file = run_python_file
    def test_current_main(self):
        result = self.run_python_file("calculator", "main.py")
        if result:
            print(result)
    def test_pkg_calculator(self):
        result = self.run_python_file("calculator", "main.py", ["3 + 5"])
        if result:
            print(result)
    def test_cat_directory(self):
        result = self.run_python_file("calculator", "tests.py")
        if result:
            print(result)
    def test_outside_dir_file(self):
        result = self.run_python_file("calculator", "../main.py")
        if result:
            print(result)
    def test_nonexistent_file(self):
        result = self.run_python_file("culcalator", "nonexistent.py")
        if result:
            print(result)
    def test_text_file(self):
        result = self.run_python_file("calculator", "lorem.txt")
        if result:
            print(result)
    
if __name__ == "__main__":
    unittest.main()
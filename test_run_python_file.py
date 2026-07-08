import unittest
from functions.run_python_file import run_python_file


class TestGetFilesInfo(unittest.TestCase):
    def test_calculator_no_params(self):
        result = run_python_file("calculator", "main.py")
        print(result)
        # self.assertEqual(res, 'Success: "." is within the working directory')


    def test_calculator_invalid_params(self):
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(result)
        # self.assertEqual(res, 'Success: "." is within the working directory')


    def test_calculator_valid_params(self):
        result = run_python_file("calculator", "tests.py")
        print(result)
        # self.assertEqual(res, 'Success: "." is within the working directory')


    def test_restricted_dir(self):
        result = run_python_file("calculator", "../main.py")
        print(result)
        # self.assertEqual(res, 'Error: Cannot list "/bin" as it is outside the permitted working directory')


    def test_nonexistant_file(self):
        result = run_python_file("calculator", "nonexistent.py")
        print(result)
        # self.assertEqual(res, 'Error: Cannot list "/bin" as it is outside the permitted working directory')


    def test_invalid_file_format(self):
        result = run_python_file("calculator", "lorem.txt")
        print(result)
        # self.assertEqual(res, 'Success: "pkg" is within the working directory')


if __name__ == "__main__":
    unittest.main()

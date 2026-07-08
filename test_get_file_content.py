import unittest
from functions.get_file_content import get_file_content


class TestGetFilesInfo(unittest.TestCase):
    def test_dummy_text_file_access(self):
        result = get_file_content("calculator", "lorem.txt")
        print(f"lorem.txt length: {len(result)}")
        print(f"lorem.txt truncated: {'truncated' in result}\n")
        # self.assertEqual(res, 'Success: "." is within the working directory')


    def test_curr_file_access(self):
        result = get_file_content("calculator", "main.py")
        print(result)
        # print(f"main.py length: {len(result)}")
        # print(f"main.py truncated: {'truncated' in result}\n")
        # self.assertEqual(res, 'Success: "pkg" is within the working directory')


    def test_child_file_access(self):
        result = get_file_content("calculator", "pkg/calculator.py")
        print(result)
        # print(f"pkg/calculator.py length: {len(result)}")
        # print(f"pkg/calculator.py truncated: {'truncated' in result}\n")
        # self.assertEqual(res, 'Error: Cannot list "/bin" as it is outside the permitted working directory')


    def test_restricted_file_access(self):
        result = get_file_content("calculator", "/bin/cat")
        print(result)
        # print(f"/bin/cat length: {len(result)}")
        # print(f"/bin/cat truncated: {'truncated' in result}\n")
        # self.assertEqual(res, 'Error: Cannot list "../" as it is outside the permitted working directory')


    def test_invalid_file_access(self):
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        print(result)
        # print(f"pkg/does_not_exist.py length: {len(result)}")
        # print(f"pkg/does_not_exist.py truncated: {'truncated' in result}\n")
        # self.assertEqual(res, 'Error: "main.py" is not a directory')


if __name__ == "__main__":
    unittest.main()

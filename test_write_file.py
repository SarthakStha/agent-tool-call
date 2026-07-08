import unittest
from functions.write_file import write_file



class TestGetFilesInfo(unittest.TestCase):
    def test_dummy_text_file_overwrite(self):
        result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        print(result)
        # self.assertEqual(res, 'Success: "." is within the working directory')


    def test_create_dir(self):
        result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        print(result)
        # self.assertEqual(res, 'Success: "pkg" is within the working directory')


    def test_restricted_dir(self):
        result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        print(result)
        # self.assertEqual(res, 'Error: Cannot list "/bin" as it is outside the permitted working directory')


if __name__ == "__main__":
    unittest.main()

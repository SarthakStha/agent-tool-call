import unittest
from functions.get_files_info import get_files_info


class TestGetFilesInfo(unittest.TestCase):
    def test_curr_dir_access(self):
        res = get_files_info("calculator", ".")
        print("Result for current directory:")
        print(res)
        # self.assertEqual(res, 'Success: "." is within the working directory')


    def test_child_dir_access(self):
        res = get_files_info("calculator", "pkg")
        print("Result for 'pkg' directory:")
        print(res)
        # self.assertEqual(res, 'Success: "pkg" is within the working directory')


    def test_restricted_dir_access(self):
        res = get_files_info("calculator", "/bin")
        print("Result for '/bin' directory:")
        print(res)
        # self.assertEqual(res, 'Error: Cannot list "/bin" as it is outside the permitted working directory')


    def test_parent_dir_access(self):
        res = get_files_info("calculator", "../")
        print("Result for '../' directory:")
        print(res)
        # self.assertEqual(res, 'Error: Cannot list "../" as it is outside the permitted working directory')


    def test_invalid_dir_access(self):
        res = get_files_info("calculator", "main.py")
        print("Result for 'main.py/' directory:")
        print(res)
        # self.assertEqual(res, 'Error: "main.py" is not a directory')


if __name__ == "__main__":
    unittest.main()


# class TestGetFilesInfo(unittest.TestCase):
#     def test_curr_dir_access(self):
#         res = get_files_info("calculator", ".")
#        self.assertEqual(res, 'Success: "." is within the working directory')


#     def test_restricted_dir_access(self):
#         res = get_files_info("calculator", "/bin")
#         self.assertEqual(res, 'Error: Cannot list "/bin" as it is outside the permitted working directory')


#     def test_parent_dir_access(self):
#         res = get_files_info("calculator", "../")
#         self.assertEqual(res, 'Error: Cannot list "../" as it is outside the permitted working directory')


#     def test_invalid_dir_access(self):
#         res = get_files_info("calculator", "main.py")
#         self.assertEqual(res, 'Error: "main.py" is not a directory')


# if __name__ == "__main__":
#     unittest.main()

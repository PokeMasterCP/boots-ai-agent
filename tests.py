from functions.run_python_file import run_python_file


def basic_tests():
    working_dir = "calculator"

    result = run_python_file(working_dir, "main.py")
    print("Results for 'main.py'")
    print(result + "\n")

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print("Results for 'main.py 3 + 5'")
    print(result + "\n")

    result = run_python_file("calculator", "tests.py")
    print("Results for 'tests.py'")
    print(result + "\n")

    result = run_python_file("calculator", "../main.py")
    print("Results for '../main.py'")
    print(result + "\n")

    result = run_python_file("calculator", "nonexistent.py")
    print("Results for 'nonexistent.py'")
    print(result + "\n")

    result = run_python_file("calculator", "lorem.txt")
    print("Results for 'lorem.txt'")
    print(result + "\n")

if __name__ == "__main__":
    basic_tests()


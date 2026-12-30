from functions.run_python_file import run_python_file

print("Print the calculator's instructions:")
print(run_python_file("calculator", "main.py"))
print("****************************************************************")

print("Run the calculator:")
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print("****************************************************************")

print("Run calculator tests:")
print(run_python_file("calculator", "tests.py"))
print("****************************************************************")

print("Run calculator with wrong directory:")
print(run_python_file("calculator", "../main.py"))
print("****************************************************************")

print("Run calculator with non-existing file:")
print(run_python_file("calculator", "nonexistent.py"))
print("****************************************************************")

print("Run calculator with wrong type of argument:")
print(run_python_file("calculator", "lorem.txt"))
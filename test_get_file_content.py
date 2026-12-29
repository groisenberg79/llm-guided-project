from functions.get_file_content import get_file_content

result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")
print()

print("Content of 'main.py':")
print(get_file_content("calculator", "main.py"))
print()

print("Content of 'pkg/calculator.py':")
print(get_file_content("calculator", "pkg/calculator.py"))
print()

print("Content of '/bin/cat':")
print(get_file_content("calculator", "/bin/cat"))
print()

print("Content of 'pkg/does_not_exist.py'")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
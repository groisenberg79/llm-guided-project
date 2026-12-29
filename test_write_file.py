from functions.write_file import write_file

print("Overwite 'lorem.txt':")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print("-------------------------")

print("Create brand new 'morelorem.text'")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print("-------------------------")

print("Try to create a 'temp.txt' file in a prohibited path:")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
from functions.get_file_content import get_file_content

# Test lorem.txt truncation
print("Testing lorem.txt truncation:")
result = get_file_content("calculator", "lorem.txt")
print(f"  Length: {len(result)}")
print(f"  Ends with: ...{result[-80:]}")
print()

# Test main.py
print("Result for 'main.py':")
result = get_file_content("calculator", "main.py")
print(result)
print()

# Test pkg/calculator.py
print("Result for 'pkg/calculator.py':")
result = get_file_content("calculator", "pkg/calculator.py")
print(result)
print()

# Test /bin/cat (should error - outside working directory)
print("Result for '/bin/cat':")
result = get_file_content("calculator", "/bin/cat")
print(f"  {result}")
print()

# Test pkg/does_not_exist.py (should error - file not found)
print("Result for 'pkg/does_not_exist.py':")
result = get_file_content("calculator", "pkg/does_not_exist.py")
print(f"  {result}")

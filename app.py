print("Hello World")
print("Test PR Review System")
print("Hiiiiiiiiiiiiiiiiiiii")


password = "123456"
print("User password:", password)

#  Potential bug (division by zero not handled)
def divide(a, b):
    return a / b

#  Unused variable
x = 10

#  Undefined variable (HIGH severity bug)
for i in range(len(my_list)):
    print(my_list[i])

#  Bad naming (not descriptive)
def f(x):
    return x * x

#  Inefficient / non-pythonic loop
numbers = [1, 2, 3, 4]
for i in range(len(numbers)):
    print(numbers[i])

#  Debug prints (should use logging)
print("Debug: function executed")

# 🔴 No error handling for risky operation
result = divide(10, 0)
print(result)
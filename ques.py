"""
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a, b = b, a

print("After swapping:")
print("a =", a)
print("b =", b)
"""
"""
def adder(a,b):
    return a+b
a=adder(4,3)
print(a)
"""
"""
a=int(input("Enter a A number:"))
b=int(input("Enter a B number:"))
c=int(input("Enter a C number:"))
if a>=b and a>=c:
    largest=a
elif b>=a and b>=c:
    largest=b
else: 
    largest=c
print("The number of largest:" ,largest)
"""
"""
a = [4, 5, 6, 7, 3]
total = 0

for i in a:
    total += i

print("The sum of numbers is:", total)
"""
"""
# Original list with duplicates
numbers = [1, 2, 3, 4, 2, 3, 5, 1]

# Convert list to set to remove duplicates
unique_numbers = set(numbers)

print("List after removing duplicates:", unique_numbers)
"""

for x in range(6):
    if x == 3:
        break
    print(x)
else:
    print("Finally finished!")

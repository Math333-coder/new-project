
def print_numbers(n):
    if n <= 0:          # Base case
        return
    print_numbers(n - 1)  # Recursive call
    print(n)              # Print after recursion

# Example usage
print_numbers(5)

"""
def print_numbers(n):
    if n<=0:
        return
    print(n)
    print_numbers(n-1)
    
print_numbers(5)
"""
"""
def factorial(n):
    if n==1:
        return(1)
    else:
        return n*factorial(n-1)
print(factorial(5))
"""
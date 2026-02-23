"""
def outer():
    print("Payment Successfully Completed")
def inner(callback):
    print("Payment Processing")
    callback()
inner(outer)
"""
def square(num):
    return num * num
def process(number, callback):
    return callback(number)
result = process(5, square)
print(result)  
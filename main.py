def multiply_tuple(numbers):
    result = 1
    for x in numbers:
        result *= x
    return result
my_tuple = (2, 3, 4, 5)
print(f"The product is: {multiply_tuple(my_tuple)}")

num_list = [10, 20, 30, 40, 50]

def my_iterator(numbers):
    for num in numbers:
        yield num

for value in my_iterator(num_list):
    print(value)

def add_number(numbers, number):
    """Додає число до списку"""
    numbers.append(number)

def show_numbers(numbers):
    """Виводить усі числа зі списку"""
    for number in numbers:
        print(number)

def sum_numbers(numbers):
    """Рахує суму чисел у списку"""
    total = 0
    for number in numbers:
        total = total + number
    return total

numbers = []

add_number(numbers, 5)
add_number(numbers, 10)
add_number(numbers, 15)

print("Числа у списку:")
show_numbers(numbers)

print("Сума:", sum_numbers(numbers))

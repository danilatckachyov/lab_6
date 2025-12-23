from functions_as_objects import square, apply_function, create_multiplier
from lambda_closures import create_counter
from higher_order import product
from comprehensions_generators import even_squares
from decorators import greet

def main():
    print("=== Демонстрация функционального программирования в Python ===")
    
    # Функции как объекты
    print("\n1. Функции как объекты:")
    print(f"apply_function(square, 5) = {apply_function(square, 5)}")
    
    # Lambda и замыкания
    print("\n2. Lambda и замыкания:")
    counter = create_counter()
    print(f"Счетчик: {counter()}, {counter()}, {counter()}")
    
    # Функции высшего порядка
    print("\n3. Функции высшего порядка:")
    print(f"Произведение чисел: {product}")
    
    # Генераторы и включения
    print("\n4. Генераторы и включения:")
    print(f"Четные квадраты: {even_squares}")
    
    # Декораторы
    print("\n5. Декораторы:")
    greet("Мария")

if __name__ == "__main__":
    main()


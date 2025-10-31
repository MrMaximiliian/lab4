import logging

# Настройка логирования
logging.basicConfig(filename='calculator.log', level=logging.INFO, format='%(asctime)s - %(message)s')

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        return "Ошибка: Деление на ноль!"
    else:
        return result

def main():
    print("Простой калькулятор")
    while True:
        print("\nВыберите операцию:")
        print("1. Сложение")
        print("2. Вычитание")
        print("3. Умножение")
        print("4. Деление")
        print("5. Выход")

        choice = input("Введите номер операции (1/2/3/4/5): ")

        if choice == '5':
            print("Выход из калькулятора.")
            break

        if choice in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Введите первое число: "))
                num2 = float(input("Введите второе число: "))
            except ValueError:
                print("Ошибка: Пожалуйста, введите числа.")
                continue

            if choice == '1':
                result = add(num1, num2)
                print(f"Результат: {result}")
                logging.info(f"Сложение: {num1} + {num2} = {result}")
            elif choice == '2':
                result = subtract(num1, num2)
                print(f"Результат: {result}")
                logging.info(f"Вычитание: {num1} - {num2} = {result}")
            elif choice == '3':
                result = multiply(num1, num2)
                print(f"Результат: {result}")
                logging.info(f"Умножение: {num1} * {num2} = {result}")
            elif choice == '4':
                result = divide(num1, num2)
                print(f"Результат: {result}")
                logging.info(f"Деление: {num1} / {num2} = {result}")
        else:
            print("Неверный ввод. Пожалуйста, выберите операцию из списка.")

if __name__ == "__main__":
    main()

import random

def main():
    print(" ИГРА 'УГАДАЙ ЧИСЛО' ===")
    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        user_input = input("Введите число от 1 до 100: ")
        if not user_input.isdigit():
            print("Введите корректное целое число.")
            continue

        guess = int(user_input)
        attempts += 1

        if guess < secret_number:
            print("Загаданное число больше")
        elif guess > secret_number:
            print("Загаданное число меньше")
        else:
            print(f"Поздравляем! Вы угадали число {secret_number} за {attempts} попыток!")
            break
if __name__ == "__main__":
    main()

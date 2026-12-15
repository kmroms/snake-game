import sys 
import time 
def main(): 
    print("Добро пожаловать в программу!") 
    print("Это простое приложение для демонстрации создания EXE файла.") 
    name = input("Введите ваше имя: ") 
    print(f"Привет, {name}!") 
    print("\nПрограмма завершится через 5 секунд...") 
    for i in range(5, 0, -1): 
        print(f"Осталось: {i} секунд") 
        time.sleep(1) 
     
    print("Спасибо за использование программы!") 
 
if __name__ == "__main__": 
    try: 
        main() 
    except KeyboardInterrupt: 
        print("\nПрограмма была прервана пользователем.") 
    except Exception as e: 
        print(f"Произошла ошибка: {e}") 
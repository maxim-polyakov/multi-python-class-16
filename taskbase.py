import multiprocessing
import time


def print_message(message):
    """Функция для вывода сообщения с задержкой"""
    time.sleep(1)
    print(message)


def print_messages_in_parallel():
    """Функция для параллельного вывода сообщений 'Hello' и 'World'"""
    # Создаем два процесса
    process1 = multiprocessing.Process(target=print_message, args=("Hello",))
    process2 = multiprocessing.Process(target=print_message, args=("World",))

    # Запускаем процессы
    process1.start()
    process2.start()

    # Ждем завершения обоих процессов
    process1.join()
    process2.join()


# Вызов функции
if __name__ == "__main__":
    print_messages_in_parallel()
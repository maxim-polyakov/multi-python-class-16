import multiprocessing
import time


def process_request(server_name, delay):
    """Функция для обработки одного запроса"""
    print(f"Запрос к серверу {server_name} начат")
    time.sleep(delay)
    print(f"Запрос к серверу {server_name} завершен")


def simulate_requests(requests):
    """Функция для имитации отправки запросов к разным серверам"""
    # Создаем список процессов
    processes = []

    # Создаем процессы для каждого запроса
    for server_name, delay in requests:
        process = multiprocessing.Process(target=process_request, args=(server_name, delay))
        processes.append(process)

    # Запускаем все процессы
    for process in processes:
        process.start()

    # Ждем завершения всех процессов
    for process in processes:
        process.join()


# Пример использования
if __name__ == "__main__":
    requests = [
        ("Server1", 2),
        ("Server2", 1),
        ("Server3", 3)
    ]
    simulate_requests(requests)
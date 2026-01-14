import multiprocessing
import time


def upload_file(filename, delay, completed_files):
    """Функция для загрузки файла"""
    time.sleep(delay)
    completed_files.put(filename)
    print(f"Файл {filename} загружен")


def monitor_file_uploads(files_info):
    """Функция для мониторинга загрузки файлов"""
    # Создаем очередь для отслеживания завершенных файлов
    completed_files = multiprocessing.Queue()

    # Создаем процессы для загрузки файлов
    processes = []
    for filename, delay in files_info:
        process = multiprocessing.Process(target=upload_file, args=(filename, delay, completed_files))
        processes.append(process)

    # Запускаем все процессы загрузки
    for process in processes:
        process.start()

    # Мониторим загрузку каждые 2 секунды
    all_files_loaded = False
    loaded_files = set()

    while not all_files_loaded:
        # Проверяем, есть ли завершенные файлы
        while not completed_files.empty():
            try:
                filename = completed_files.get_nowait()
                loaded_files.add(filename)
            except:
                break

        # Выводим список загруженных файлов
        print(f"Загруженные файлы: {sorted(loaded_files)}")

        # Проверяем, завершены ли все загрузки
        all_files_loaded = len(loaded_files) == len(files_info)

        # Если не все файлы загружены, ждем 2 секунды
        if not all_files_loaded:
            time.sleep(2)

    # Дожидаемся завершения всех процессов
    for process in processes:
        process.join()

    print("Все файлы загружены!")


# Пример использования
if __name__ == "__main__":
    files_info = [
        ("file1.txt", 3),
        ("file2.txt", 1),
        ("file3.txt", 4),
        ("file4.txt", 2)
    ]
    monitor_file_uploads(files_info)
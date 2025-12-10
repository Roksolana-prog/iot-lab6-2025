import os                                         # робота з файлами
import logging                                    # логування
from functools import wraps                       # декоратор  


# винятки
class FileNotFound(Exception):
    """Файл не знайдено"""
    def __init__(self, filepath):
        super().__init__(f"Файл не існує: {filepath}")


class FileCorrupted(Exception):
    """Файл пошкоджений або недоступний"""
    def __init__(self, filepath, reason=""):
        msg = f"Файл пошкоджено: {filepath}"
        if reason:
            msg += f" ({reason})"
        super().__init__(msg)

# декоратори
def logged(exception_type=Exception, mode="console"):
    """
    Параметризований декоратор для логування
    exception_type - тип винятку для логування
    mode - console/file/yaml
    """
    
    if mode not in ("console", "file", "yaml"):
        raise ValueError("Режим повинен бути 'console', 'file' або 'yaml'")

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Створення окремого logger для кожного рівня
            logger = logging.getLogger(f"FileLogger_{mode}")
            logger.setLevel(logging.INFO)

            logger.handlers.clear()  # Очищення старих хендлерів щоб не було дублювання
           
            if mode == "console":                         # перевірка
                handler = logging.StreamHandler()
                log_file = None
            elif mode == "file":
                handler = logging.FileHandler("logs.txt", encoding="utf-8")
                log_file = "logs.txt"
            elif mode == "yaml":
                handler = logging.FileHandler("logs.yaml", encoding="utf-8")
                log_file = "logs.yaml"

            formatter = logging.Formatter("%(asctime)s - [%(levelname)s] - %(message)s")
            handler.setFormatter(formatter)
            logger.addHandler(handler)

            try:
                logger.info(f"Виконання методу '{func.__name__}'")
                result = func(*args, **kwargs)
                logger.info(f"Метод '{func.__name__}' завершено успішно")
                return result

            except exception_type as e:
                logger.error(f"Помилка ({exception_type.__name__}): {str(e)}")
                raise

            except Exception as e:
                logger.error(f"Несподівана помилка: {type(e).__name__}: {str(e)}")
                raise

        return wrapper
    return decorator



class FileManager:
    """
    Клас для роботи з файлом (читання, запис, дописування)
    """

    @logged(FileNotFound, mode="console")
    @logged(FileCorrupted, mode="console")
    def __init__(self, filepath):
        self.filepath = filepath

        if not os.path.exists(filepath):
            raise FileNotFound(filepath)

        if not os.path.isfile(filepath):
            raise FileCorrupted(filepath, "Це не файл, а директорія")

    @logged(FileCorrupted, mode="file")
    def read(self):
        """Читання файлу"""
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            raise FileCorrupted(self.filepath, str(e))

    @logged(FileCorrupted, mode="file")
    def write(self, text):
        """Перезапис файлу"""
        try:
            with open(self.filepath, "w", encoding="utf-8") as f:
                f.write(text)
        except Exception as e:
            raise FileCorrupted(self.filepath, str(e))

    @logged(FileCorrupted, mode="yaml")
    def append(self, text):
        """Дописування у файл без видалення старих даних"""
        try:
            with open(self.filepath, "a", encoding="utf-8") as f:
                f.write(text)
        except Exception as e:
            raise FileCorrupted(self.filepath, str(e))



def main():
    test_file = "example.txt"
    with open(test_file, "w", encoding="utf-8") as f:
        f.write("Початковий вміст.\n")

    print("=== Демонстрація роботи ===")

    try:
        fm = FileManager(test_file)

        print("Читання файлу...")
        print(fm.read())

        print("Запис...")
        fm.write("Новий текст.\n")

        print("Дописування...")
        fm.append("Додано ще один рядок!\n")

        print("Оновлений вміст:")
        print(fm.read())

    except Exception as e:
        print("Помилка:", e)


if __name__ == "__main__":
    main()

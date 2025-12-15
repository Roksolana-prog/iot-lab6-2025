import os
import logging
from functools import wraps


class FileNotFound(Exception):
    """File not found"""
    def __init__(self, filepath):
        super().__init__(f"File does not exist: {filepath}")


class FileCorrupted(Exception):
    """File is corrupted or unavailable"""
    def __init__(self, filepath, reason=""):
        msg = f"File is corrupted: {filepath}"
        if reason:
            msg += f" ({reason})"
        super().__init__(msg)


def logged(exception_type=Exception, mode="console"):
    """
    Parameterized decorator for logging
    exception_type - type of exception to log
    mode - console/file/yaml
    """

    if mode not in ("console", "file", "yaml"):
        raise ValueError("Mode must be 'console', 'file', or 'yaml'")

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            logger = logging.getLogger(f"FileLogger_{mode}")
            logger.setLevel(logging.INFO)

            logger.handlers.clear()  
            if mode == "console":  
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
                logger.info(f"Executing method '{func.__name__}'")
                result = func(*args, **kwargs)
                logger.info(f"Method '{func.__name__}' completed successfully")
                return result

            except exception_type as e:
                logger.error(f"Error ({exception_type.__name__}): {str(e)}")
                raise

            except Exception as e:
                logger.error(f"Unexpected error: {type(e).__name__}: {str(e)}")
                raise

        return wrapper
    return decorator


class FileManager:
    """
    Class for working with a file (reading, writing, appending)
    """

    @logged(FileNotFound, mode="console")
    @logged(FileCorrupted, mode="console")
    def __init__(self, filepath):
        self.filepath = filepath

        if not os.path.exists(filepath):
            raise FileNotFound(filepath)

        if not os.path.isfile(filepath):
            raise FileCorrupted(filepath, "This is not a file, but a directory")

    @logged(FileCorrupted, mode="file")
    def read(self):
        """Reading a file"""
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            raise FileCorrupted(self.filepath, str(e))

    @logged(FileCorrupted, mode="file")
    def write(self, text):
        """Overwriting a file"""
        try:
            with open(self.filepath, "w", encoding="utf-8") as f:
                f.write(text)
        except Exception as e:
            raise FileCorrupted(self.filepath, str(e))

    @logged(FileCorrupted, mode="yaml")
    def append(self, text):
        """Appending to a file without deleting old data"""
        try:
            with open(self.filepath, "a", encoding="utf-8") as f:
                f.write(text)
        except Exception as e:
            raise FileCorrupted(self.filepath, str(e))


def main():
    test_file = "example.txt"
    with open(test_file, "w", encoding="utf-8") as f:
        f.write("Initial content.\n")

    print("=== Demonstration of work ===")

    try:
        fm = FileManager(test_file)

        print("Reading file...")
        print(fm.read())

        print("Writing...")
        fm.write("New text.\n")

        print("Appending...")
        fm.append("Added another line!\n")

        print("Updated content:")
        print(fm.read())

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
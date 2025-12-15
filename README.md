# iot-lab6-2025
Laboratory Work 6

Develop a class for working with a file.
The class must include basic methods such as reading from a file, writing to a file, and appending data to a file (while preserving the previous content).
The file path and file name must be passed through the class constructor.
When creating an instance of the class, it is necessary to check whether the file exists.
If the file does not exist, an appropriate exception must be raised.
When reading from or writing to the file, if the file is corrupted or writing is not possible, an appropriate exception must be raised.
You must create your own custom exceptions for these cases.
Additionally, develop a decorator for logging file operations such as writing, reading, and creating a file.
A parameterized decorator logged should accept an exception type and a logging mode as arguments.
The mode can be "console" or "file".
If an exception occurs inside a decorated method, it must be logged using the logging module.
In console mode, logs should be printed to the console; in file mode, logs should be written to a log file.
Custom exceptions for clearly distinguishing file‑related problems:
- File not found (FileNotFound)
- File corrupted (issues with access or reading the file) (FileCorrupted)
Types of log output files:
- text
- yaml





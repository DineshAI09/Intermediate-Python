# Intermediate Python Projects

This repository contains a collection of intermediate-level Python examples and exercises covering object-oriented programming, file handling, networking, databases, XML parsing, threading, and logging. It is organized as a learning resource with both Jupyter notebooks and standalone Python scripts.

## Repository Overview

- `ClassObject.ipynb` - Examples for classes and objects in Python.
- `Inheritance.ipynb` - Inheritance concepts and examples.
- `Events.ipynb` - Event-driven programming topics in Python.
- `Logging.ipynb` - Logging module examples and best practices.
- `Multithreading.ipynb` - Multithreading basics and thread examples.
- `Queues.ipynb` - Queue usage in threading and inter-thread communication.
- `Thread-Synchronization.ipynb` - Locking and synchronization examples.
- `recrusion.ipynb` - Recursive function demonstrations.
- `Daemon.ipynb` - Daemon threads and background processing examples.
- `database.py` - SQLite example creating a `student` table, inserting records, and querying results.
- `xml/main.py` - XML parsing example reading `students.xml` and printing student data.
- `sockets/server.py` - Simple TCP socket server example.
- `sockets/client.py` - Simple TCP socket client example.

## Getting Started

### Prerequisites

- Python 3.8 or later
- `sqlite3` module (included with standard Python installations)

### Running the examples

1. Open a terminal in the repository root:

```bash
cd d:/Intermediate-Python
```

2. Run the database example:

```bash
python database.py
```

3. Run the XML parser example:

```bash
python xml/main.py
```

4. Run the socket examples in separate terminals:

Terminal 1:
```bash
python sockets/server.py
```

Terminal 2:
```bash
python sockets/client.py
```

## Notes

- The notebooks demonstrate core Python concepts and are intended for study or demonstration.
- The scripts illustrate practical examples of working with databases, XML, and socket communication.
- The repository can be extended with additional examples or refactored into a package for teaching or portfolio use.

## License

This repository is provided as an educational example. Feel free to use, modify, and share the code.

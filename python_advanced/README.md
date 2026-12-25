# Python Advanced

Python topics beyond the fundamentals.

## Overview

This directory contains projects focused on developing
advanced Python programming skills.

Each project explores different concepts and provides
practical exercises to strengthen Python knowledge.

## Projects

| Folder | Description |
|--------|-------------|
| [`file_handling`](./file_handling) | Reading and writing files |

Each folder contains its own `README.md` with a detailed
description of the project and its files.

## Learning Objectives

Through these projects, I aim to:

- Strengthen my understanding of Python programming.
- Practice working with files and data.
- Improve code organization and readability.
- Develop problem-solving skills.
- Build confidence using Python in practical applications.

## Project Structure

```text
python_advanced/
│
├── README.md
│
└── file_handling/
    ├── README.md
    ├── read_file.py
    ├── write_file.py
    └── append_write.py
```

## Skills Practiced

- Python 3
- File handling
- Reading and writing UTF-8 text files
- Using the `with` statement
- Understanding file modes
- Organizing Python projects
- Writing project documentation

## Usage

Run this from inside `file_handling/`. It creates `notes.txt`, adds a line and prints it:

```bash
python3 -c "from write_file import write_file; from append_write import append_write; from read_file import read_file; write_file('notes.txt', 'Hello\n'); append_write('notes.txt', 'World\n'); read_file('notes.txt')"
```

## Author

**Lea**

GitHub: [leanieves29](https://github.com/leanieves29)

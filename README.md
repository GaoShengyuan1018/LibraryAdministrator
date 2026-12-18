# Library Administrator

A console-based library management application written in Python. The program lets a librarian add, remove, check, lend and return books, and keeps the catalogue between runs by saving it to a text file.

## Features

- Add books (title, author, publisher, price, amount)
- Remove a book by title
- Check (list) all books
- Lend a book (decreases the amount in stock)
- Return a book (increases the amount in stock)
- Save the catalogue to `books.txt`
- Load the catalogue from `books.txt` on start-up

## How to run

Requires Python 3 (no third-party packages).

```
python main.py
```

## Data file

`books.txt` in the same folder as `main.py`: one book per line, fields separated by `|`:

```
title|author|publisher|price|amount
```

## Project structure

- `main.py` - menu loop and user input
- `library.py` - `Library` class with the book operations and file handling

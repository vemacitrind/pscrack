# Password Cracker - Advanced Dictionary Generator

A Python-based password dictionary generator that creates comprehensive password combinations using names, dates, and numbers with advanced character substitutions and case variations.

## Features

- Multiple case variations (lowercase, uppercase, capitalize, alternating)
- Character substitutions (a->@, e->3, o->0, i->!, s->$)
- Name processing with surname/first name combinations
- 3+3 letter splitting for 6-character names
- Date parsing and variant generation
- Multiple separator combinations
- Minimum password length filtering (6 characters)
- Length-based sorting
- Progress tracking with loading bar
- File output with customizable filename

## Installation

Do i have to teach you ?!

## Usage

### Basic Usage
```bash
python3 pscrack.py --names Alice Bob --numbers 123 456 --output passwords.txt
```

### With Dates
```bash
python3 pscrack.py --names John Smith --dates 15-03-1990 22-12-1985 --numbers 007 999
```

### Advanced Example
```bash
python3 pscrack.py --names Khan Salman Charlie --dates 01-01-2000 --numbers 1991 1992 1998 --output advanced.txt
```

## Parameters

- `--names`: List of names (required)
- `--dates`: List of dates in dd-mm-yyyy format (optional)
- `--numbers`: List of numbers (optional)
- `--output`: Output filename (default: passwords.txt)

## Name Processing Logic

- **Two names**: First name treated as surname, second as first name
- **More than two names**: First two processed as surname/name, rest as regular names
- **Six-letter names**: Automatically split into 3+3 character combinations

## Character Substitutions

- `a` or `A` -> `@`
- `o` or `O` -> `0`
- `i` or `I` -> `!`
- `s` or `S` -> `$`
- `e` or `E` -> `3`

**Do not use this tool for unauthorized access to systems or accounts.**

## Contributing

Contributions to enhance the functionality, accuracy, or usability of this script are welcome. Please feel free to fork the repository, make changes, and submit a pull request. For significant changes, kindly open an issue first to discuss the proposed changes.
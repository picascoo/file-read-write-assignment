# File Read & Write Assignment 🖋️🧪

This Python program reads a file specified by the user, applies a modification to its contents, and writes the modified data to a new file. The program also handles common file-related errors gracefully.

---

## Features

- Prompts the user to input the name of the file to read.
- Reads the file content line by line.
- Modifies each line (e.g., reverses the text).
- Prompts the user for the output filename.
- Writes the modified content to the output file.
- Handles errors such as:
  - File not found
  - Permission denied
  - Other unexpected errors

---

## Usage

1. Run the Python script:

   ```bash
   python file_read_write.py
2. Enter the filename you want to read when prompted.

3. Enter the filename to save the modified output.
4. Example

If the input file contains:

Hello World
Python Programming


The output file will contain (assuming the modification reverses lines):

dlroW olleH
gnimmargorP nohtyP

Requirements

Python 3.x

File Structure
file-read-write-assignment/
│
├── file_read_write.py       # Main Python script
└── README.md                # Project documentation

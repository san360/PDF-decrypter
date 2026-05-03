# PDF Password Remover and Decrypter

A powerful Python tool to remove password protection, unlock, and decrypt PDF files using `pypdf`. This tool helps you remove passwords from protected PDF documents, unlock secured PDFs, and decrypt encrypted PDF files easily.

## Features

- Remove PDF passwords and security restrictions
- Unlock password-protected PDF files
- Decrypt secured PDF documents
- Simple command-line interface and Flask web UI
- Preserves original PDF structure including fonts and non-Latin scripts (Hindi, etc.)
- Reads password from `.env` file, CLI argument, or web UI input
- Fast and efficient processing

## Prerequisites

- Python 3.x

## Installation

1. Create a virtual environment (recommended):
```bash
python -m venv venv
```

2. Activate the virtual environment:
- On Windows:
```bash
venv\Scripts\activate
```
- On Unix or MacOS:
```bash
source venv/bin/activate
```

3. Install the required packages:
```bash
pip install -r requirements.txt
```

## Usage

### Command Line

```bash
python unlocker.py <pdf_file> [password]
```

If no password is provided, it reads from `PDF_PASSWORD` in the `.env` file.

### Flask Web App

```bash
python app.py
```

Open `http://localhost:5000` in your browser, upload your PDF and enter the password.

### Environment File

Create a `.env` file with your default password:
```
PDF_PASSWORD=your_password_here
```

## Notes

- The unlocked PDF is saved in the `temp` directory with the original filename
- The script will create the `temp` directory if it doesn't exist

## License

MIT License

## Author

vikflow
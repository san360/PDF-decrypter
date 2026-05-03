from pypdf import PdfReader, PdfWriter
from dotenv import load_dotenv
import os
import sys

load_dotenv()

def unlock_pdf(input_path, password=None):
    """Unlock a password-protected PDF and save it with the original name in temp/."""
    os.makedirs('temp', exist_ok=True)

    if password is None:
        password = os.getenv('PDF_PASSWORD', '')

    reader = PdfReader(input_path)
    if reader.is_encrypted:
        reader.decrypt(password)

    writer = PdfWriter(clone_from=reader)

    filename = os.path.basename(input_path)
    output_path = os.path.join('temp', filename)
    with open(output_path, 'wb') as f:
        writer.write(f)

    return output_path

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python unlocker.py <pdf_file> [password]")
        sys.exit(1)

    pdf_file = sys.argv[1]
    pwd = sys.argv[2] if len(sys.argv) > 2 else None
    output = unlock_pdf(pdf_file, pwd)
    print(f"Unlocked PDF saved to: {output}")
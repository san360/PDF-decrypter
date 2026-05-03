from flask import Flask, render_template_string, request, send_file
import tempfile
import os
from unlocker import unlock_pdf

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>PDF Password Remover</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; background: #f5f5f5; }
        h1 { color: #333; }
        .form-group { margin: 15px 0; }
        label { display: block; margin-bottom: 5px; font-weight: bold; }
        input[type="file"], input[type="password"] { width: 100%; padding: 8px; box-sizing: border-box; }
        button { background: #4CAF50; color: white; padding: 10px 20px; border: none; cursor: pointer; font-size: 16px; border-radius: 4px; }
        button:hover { background: #45a049; }
        .error { color: red; margin: 10px 0; }
        .success { color: green; margin: 10px 0; }
    </style>
</head>
<body>
    <h1>PDF Password Remover</h1>
    <p>Upload a password-protected PDF to remove its encryption.</p>
    {% if error %}<p class="error">{{ error }}</p>{% endif %}
    <form method="POST" enctype="multipart/form-data">
        <div class="form-group">
            <label>Choose a PDF file:</label>
            <input type="file" name="pdf_file" accept=".pdf" required>
        </div>
        <div class="form-group">
            <label>PDF Password:</label>
            <input type="password" name="password" placeholder="Enter PDF password">
        </div>
        <button type="submit">Unlock PDF</button>
    </form>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        pdf_file = request.files.get('pdf_file')
        password = request.form.get('password', '')

        if not pdf_file or pdf_file.filename == '':
            return render_template_string(HTML_TEMPLATE, error="Please upload a PDF file.")

        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            pdf_file.save(tmp)
            tmp_path = tmp.name

        try:
            output_path = unlock_pdf(tmp_path, password)
            response = send_file(
                output_path,
                as_attachment=True,
                download_name=pdf_file.filename,
                mimetype='application/pdf',
            )
            return response
        except Exception as e:
            return render_template_string(HTML_TEMPLATE, error=f"Failed to unlock PDF: {e}")
        finally:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)

    return render_template_string(HTML_TEMPLATE, error=None)

if __name__ == '__main__':
    app.run(debug=True, port=5000)

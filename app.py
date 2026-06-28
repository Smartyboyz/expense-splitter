from flask import Flask , render_template, request
from utils.ai_helper import analyze_bill
import os

app = Flask(__name__)
app.config['upload_folder'] = 'uploads'
os.makedirs(app.config['upload_folder'], exist_ok=True) 

@app.route('/', methods = ['GET','POST'])
def home():
    items = []
    total = 0
    error = None

    if request.method == 'POST':
        image = request.files['Image']

        if image.filename:
            image_path = os.path.join(app.config['upload_folder'], image.filename)
            image.save(image_path)

            data = analyze_bill(image_path)

            if "error" in data:
                error = data["error"]
            else:
                items = data.get("items", [])
                total = data.get("total", 0)

    return render_template(
        "index.html",
        items=items,
        total=total,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
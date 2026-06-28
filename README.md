# 🧾 Expense Splitter

An AI-powered web app that reads bill/receipt images and extracts itemized expenses automatically — built with Flask and the Google Gemini API.

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.x-black?style=flat-square&logo=flask)
![Gemini](https://img.shields.io/badge/Google%20Gemini-AI-orange?style=flat-square&logo=google)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## ✨ What It Does

Upload a photo of any restaurant bill, grocery receipt, or invoice — the app sends it to Google's Gemini vision model, extracts every line item and its price, and displays them in a clean breakdown with the total.

No manual typing. No OCR setup. Just upload and read.

---

## 📸 Features

- 📤 Upload any receipt image (JPG, PNG, WEBP, etc.)
- 🤖 AI-powered extraction via Google Gemini (`gemini-2.5-flash-lite`)
- 🧾 Displays all items with individual prices and total
- 🔄 Auto-retry on temporary server errors (503)
- ❌ Friendly error messages for rate limits, bad images, and API issues
- 👁️ Live image preview before submitting
- 📱 Responsive UI for desktop and mobile

---

## 🗂️ Project Structure

```
expense-splitter/
│
├── app.py                  # Flask app — routes and request handling
├── utils/
│   └── ai_helper.py        # Gemini API integration and bill analysis
│
├── templates/
│   └── index.html          # Main UI template (Jinja2)
│
├── static/
│   ├── style.css           # App styling
│   └── script.js           # Image preview script
│
├── uploads/                # Temporarily stores uploaded images
├── .env                    # Your API key (never commit this)
├── .gitignore
└── requirements.txt
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/expense-splitter.git
cd expense-splitter
```

### 2. Create a Virtual Environment

```bash
python -m venv venv

# On macOS/Linux
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Get a Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com)
2. Click **Get API key** → **Create API key in new project**
3. Copy the key

### 5. Set Up Your `.env` File

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_api_key_here
```

> ⚠️ Never commit this file. It's already covered in `.gitignore`.

### 6. Create the Uploads Folder

```bash
mkdir uploads
```

### 7. Run the App

```bash
python app.py
```

Open your browser and visit: **http://127.0.0.1:5000**

---

## 📦 Requirements

```
flask
google-genai
pillow
python-dotenv
```

Generate `requirements.txt` with:

```bash
pip freeze > requirements.txt
```

---

## 🔧 How It Works

```
User uploads image
       │
       ▼
Flask saves image to /uploads
       │
       ▼
ai_helper.py opens image with Pillow
       │
       ▼
Image + prompt sent to Gemini API
       │
       ▼
Gemini returns structured JSON
    {
      "items": [{"name": "...", "price": ...}],
      "total": ...
    }
       │
       ▼
Flask renders items in index.html
```

The prompt instructs Gemini to return **only valid JSON** — no markdown, no explanation. The response is stripped of any accidental code fences and parsed directly.

---

## ⚠️ Error Handling

The app gracefully handles all common API failure modes:

| Error | Cause | User Message |
|-------|-------|--------------|
| `429 RESOURCE_EXHAUSTED` | Hit the free tier daily limit (20 req/day for 2.5-flash) | "Daily request limit reached. Try again tomorrow." |
| `503 UNAVAILABLE` | Gemini servers temporarily overloaded | Auto-retries 3× with 3s delay, then shows friendly message |
| `404 NOT_FOUND` | Wrong model name or deprecated model | "AI model unavailable." |
| `JSONDecodeError` | Gemini returned non-JSON (e.g. non-bill image) | "Could not read the bill. Try a clearer image." |

---

## 🆓 Free Tier Limits

The app uses `gemini-2.5-flash-lite` by default, which has a higher free quota than `gemini-2.5-flash`.

| Model | Free Requests/Day |
|-------|------------------|
| `gemini-2.5-flash` | ~20/day |
| `gemini-2.5-flash-lite` | Higher quota (recommended) |

To increase limits, enable billing at [Google AI Studio](https://aistudio.google.com).

---

## 🙈 .gitignore

Make sure your `.gitignore` includes:

```
.env
uploads/
venv/
__pycache__/
*.pyc
.DS_Store
```

---

## 🛣️ Roadmap / Ideas

- [ ] Split bill evenly among N people
- [ ] Let users edit/remove extracted items
- [ ] Export breakdown as PDF
- [ ] Support multi-page receipts
- [ ] Add currency detection

---

## 🤝 Contributing

Pull requests are welcome! For major changes, open an issue first to discuss what you'd like to change.

1. Fork the repo
2. Create your feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add your feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a pull request

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

Built with 🤖 + ☕ — feel free to reach out or open an issue if something breaks!

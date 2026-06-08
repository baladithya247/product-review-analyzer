# Product Review Analyzer

AI-powered Product Review Analyzer built using:

- Streamlit
- Google Gemini
- FastAPI
- Pydantic

## Features

- Sentiment Analysis
- Review Score
- Key Point Extraction
- AI Generated Summary
- Structured JSON Output

## Demo

Upload screenshots inside screenshots folder.

## Installation

```bash
git clone https://github.com/yourusername/product-review-analyzer.git

cd product-review-analyzer

pip install -r requirements.txt
```

Create .env file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Run:

```bash
streamlit run app.py
```

## Project Structure

```text
product-review-analyzer/
├── app.py
├── model.py
├── parser.py
├── prompt.py
├── main.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```
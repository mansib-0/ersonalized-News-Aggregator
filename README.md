# Personalized News Aggregator

An AI-powered web application that fetches news articles from URLs and generates concise summaries using state-of-the-art Natural Language Processing (NLP).

## Features
- Web scraping with `BeautifulSoup` to extract article text.
- AI Summarization using HuggingFace's `distilbart-cnn-12-6` model.
- Interactive user interface built with `Streamlit`.
- User interest selection panel.

## Installation

1. Clone the repository:
```bash
git clone https://github.com/mansib-0/ersonalized-News-Aggregator.git
cd Personalized-News-Aggregator
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the Streamlit application:
```bash
streamlit run app.py
```

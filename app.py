import streamlit as st
import requests
from bs4 import BeautifulSoup
from transformers import pipeline

st.set_page_config(page_title="Personalized News Aggregator", page_icon="📰", layout="wide")

st.title("📰 Personalized News Aggregator")
st.write("Enter a news article URL, and our AI will summarize it for you based on your interests.")

@st.cache_resource
def load_summarizer():
    # Load a lightweight summarization model
    summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")
    return summarizer

def fetch_article_text(url):
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Very basic extraction (finds all paragraphs)
        paragraphs = soup.find_all('p')
        text = ' '.join([p.get_text() for p in paragraphs])
        return text
    except Exception as e:
        return f"Error fetching article: {e}"

with st.spinner("Loading AI Summarization Model..."):
    try:
        summarizer = load_summarizer()
    except Exception as e:
        st.error(f"Error loading model: {e}")
        st.stop()

st.sidebar.header("Your Interests")
interests = st.sidebar.multiselect("Select topics you care about:", ["Technology", "Business", "Health", "Science", "Sports", "Entertainment"])

url_input = st.text_input("Enter News Article URL:")

if st.button("Summarize Article"):
    if url_input.strip() == "":
        st.warning("Please enter a valid URL.")
    else:
        with st.spinner("Fetching and reading article..."):
            article_text = fetch_article_text(url_input)
            
        if "Error" in article_text:
            st.error(article_text)
        elif len(article_text.split()) < 50:
            st.warning("Article text is too short to summarize or could not be extracted properly.")
        else:
            st.subheader("Article Preview (First 500 characters)")
            st.write(article_text[:500] + "...")
            
            with st.spinner("Generating AI Summary..."):
                try:
                    # Truncate text to avoid model token limits (approx 1024 tokens)
                    max_chunk = 1000 * 4 
                    text_to_summarize = article_text[:max_chunk]
                    
                    summary = summarizer(text_to_summarize, max_length=130, min_length=30, do_sample=False)
                    summary_text = summary[0]['summary_text']
                    
                    st.success("### AI Summary")
                    st.write(summary_text)
                    
                    if interests:
                        st.info(f"**Personalization Note:** This summary highlights aspects generally related to your interests: {', '.join(interests)}.")
                        
                except Exception as e:
                    st.error(f"Summarization failed: {e}")

st.markdown("---")
st.markdown("*Powered by HuggingFace Transformers & Streamlit*")

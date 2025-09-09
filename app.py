import streamlit as st
import matplotlib.pyplot as plt
import pdfplumber
from docx import Document
import io
from wordcloud import WordCloud
from collections import Counter
import re

# Extract text from PDF
def extract_text_from_pdf(iobytes):
    with pdfplumber.open(io.BytesIO(iobytes)) as doc:
        pages = [page.extract_text() for page in doc.pages if page.extract_text()]
    return ' '.join(pages)

# Extract text from Word
def extract_text_from_word(iobytes):
    doc = Document(io.BytesIO(iobytes))
    paras = [para.text for para in doc.paragraphs]
    return ' '.join(paras)

# Generate Word Cloud
def gen_wordcloud(text):
    wc = WordCloud(width=800, height=400, background_color='white').generate(text)
    fig, ax = plt.subplots(figsize=(10, 7))
    ax.imshow(wc, interpolation='bilinear')
    ax.axis('off')
    st.pyplot(fig)

# Generate Bar Chart of Top Words
def gen_barchart(text, top_n=15):
    # Simple tokenization
    words = re.findall(r'\b\w+\b', text.lower())
    counter = Counter(words)
    common_words = counter.most_common(top_n)

    labels, values = zip(*common_words)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(labels, values)
    ax.set_title(f"Top {top_n} Most Frequent Words")
    ax.set_ylabel("Frequency")
    ax.set_xticklabels(labels, rotation=45, ha="right")
    st.pyplot(fig)

# Main app
st.set_page_config(layout='centered')
st.title("📊 Word Cloud & Frequency Analysis from PDF/WORD")

uploaded = st.file_uploader("Upload a PDF or Word file", type=["pdf", "docx"])

if uploaded:
    iobytes = uploaded.read()
    if uploaded.name.lower().endswith("pdf"):
        text = extract_text_from_pdf(iobytes)
    else:
        text = extract_text_from_word(iobytes)

    if not text.strip():
        st.warning("⚠️ No extractable text found in this file.")
    else:
        # User selects visualization
        option = st.selectbox(
            "Choose a visualization:",
            ["Word Cloud", "Top Frequent Words (Bar Chart)"]
        )

        if option == "Word Cloud":
            gen_wordcloud(text)
        else:
            gen_barchart(text)

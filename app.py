import streamlit as st
import pdfplumber
import docx
import os
import re
import io
import datetime
import pandas as pd
import collections
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# Page Config
st.set_page_config(page_title="Smart File Vault", page_icon="📁", layout="wide")
st.title("🗂️ Smart File Vault - AI-Powered File Management")

# Upload Section
st.sidebar.header("📁 Upload Files")
uploaded_files = st.sidebar.file_uploader("Upload multiple files", type=["pdf", "docx", "txt"], accept_multiple_files=True)

# File Reader Functions
def read_txt(file):
    return file.read().decode("utf-8")

def read_docx(file):
    doc = docx.Document(file)
    return "\n".join([para.text for para in doc.paragraphs])

def read_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def extract_content(file, filename):
    ext = filename.split('.')[-1].lower()
    if ext == "txt":
        return read_txt(file)
    elif ext == "docx":
        return read_docx(file)
    elif ext == "pdf":
        return read_pdf(file)
    else:
        return "Unsupported format"

# Main Area
if uploaded_files:
    all_file_data = []

    for uploaded_file in uploaded_files:
        file_name = uploaded_file.name
        file_size = len(uploaded_file.getvalue())
        upload_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        content = extract_content(uploaded_file, file_name)
        word_list = re.findall(r'\b\w+\b', content.lower())
        char_count = len(content)
        word_count = len(word_list)
        sentence_count = content.count('.') + content.count('!') + content.count('?')

        word_freq = collections.Counter(word_list)

        all_file_data.append({
            "File Name": file_name,
            "Size (KB)": round(file_size / 1024, 2),
            "Words": word_count,
            "Characters": char_count,
            "Sentences": sentence_count,
            "Content": content,
            "Top Words": word_freq.most_common(5)
        })

    df_summary = pd.DataFrame([{k: v for k, v in d.items() if k != "Content" and k != "Top Words"} for d in all_file_data])

    st.subheader("🗂️ File Summary Table")
    st.dataframe(df_summary)

    # Show each file content
    st.subheader("📄 Detailed View")
    for file_data in all_file_data:
        with st.expander(f"🔍 {file_data['File Name']}"):
            st.markdown(f"**Size:** {file_data['Size (KB)']} KB")
            st.markdown(f"**Words:** {file_data['Words']}")
            st.markdown(f"**Characters:** {file_data['Characters']}")
            st.markdown(f"**Sentences:** {file_data['Sentences']}")
            st.markdown("**Top 5 Words:**")
            for word, count in file_data['Top Words']:
                st.write(f"- `{word}`: {count}")

            st.text_area("🗂️ File Content", file_data["Content"], height=200)

            # Word Cloud
            st.markdown("###  Word Cloud")
            wordcloud = WordCloud(width=800, height=300, background_color='white').generate(file_data["Content"])
            fig, ax = plt.subplots()
            ax.imshow(wordcloud, interpolation='bilinear')
            ax.axis("off")
            st.pyplot(fig)

            # Download Button
            download_buffer = io.StringIO()
            download_buffer.write(file_data['Content'])
            st.download_button("⬇️ Download File Text", download_buffer.getvalue(), file_name=f"{file_data['File Name']}_content.txt")

else:
    st.info("Upload multiple files to get started with Smart File Vault 🗂️")

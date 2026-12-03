# Smart File Vault — Document Analyzer Pro

A Streamlit web application for uploading, inspecting, and analyzing `.txt`, `.pdf`, and `.docx` documents with summary metrics, word frequency analysis, word cloud generation, and text export.

## Features

- **Multi-File Upload**: Upload and analyze multiple `.pdf`, `.docx`, and `.txt` files simultaneously
- **Document Parsing**: Extracts text from PDFs (`pdfplumber`), Word documents (`python-docx`), and plain-text files
- **Summary Metrics Table**: Displays file size (KB), word count, character count, and sentence count for every uploaded document
- **Detailed Per-File Inspection**:
  - Top 5 most frequent words
  - Scrollable extracted text preview
  - Generated `WordCloud` visualization (`wordcloud` + `matplotlib`)
  - One-click `.txt` download of extracted file content

## Project Structure

```text
Analyzer_pro/
├── app.py
├── requirnments.txt
├── .streamlit
├── readme.md
└── .gitignore
```

## Tech Stack

- **Python**, **Streamlit**
- **Pandas**
- **pdfplumber**, **python-docx**
- **WordCloud**, **Matplotlib**

## Getting Started

1. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirnments.txt
   pip install python-docx
   ```

3. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

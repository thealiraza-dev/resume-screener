"""Utility functions for extracting text from resume files."""

import re
from io import BytesIO
from docx import Document
from PyPDF2 import PdfReader

def extract_pdf_text(uploaded_file):
    """
    Extracts text from a PDF file.
    
    Args:
        uploaded_file: Streamlit uploaded file object.
        
    Returns:
        Clean text content as a string. Returns empty string if extraction fails.
    """
    try:
        # Create a PDF reader from the uploaded file bytes
        pdf_reader = PdfReader(BytesIO(uploaded_file.getvalue()))
        text_content = ""
        # Iterate through each page and extract text
        for page_num in range(len(pdf_reader.pages)):
            page_text = pdf_reader.pages[page_num].extract_text()
            if page_text:
                text_content += page_text + "\n"
        # Normalize whitespace: replace multiple spaces/newlines with a single space
        text_content = re.sub(r'\s+', ' ', text_content).strip()
        return text_content
    except Exception as e:
        # Return empty string if any error occurs
        return ""

def extract_docx_text(uploaded_file):
    """
    Extracts text from a DOCX file.
    
    Args:
        uploaded_file: Streamlit uploaded file object.
        
    Returns:
        Clean text content as a string. Returns empty string if extraction fails.
    """
    try:
        # Load the document from the uploaded file bytes
        document = Document(BytesIO(uploaded_file.getvalue()))
        # Extract text from each paragraph
        text_content = "\n".join([para.text for para in document.paragraphs])
        # Normalize whitespace
        text_content = re.sub(r'\s+', ' ', text_content).strip()
        return text_content
    except Exception as e:
        return ""

def extract_resume_text(uploaded_file):
    """
    Determines file type and extracts text accordingly.
    
    Args:
        uploaded_file: Streamlit uploaded file object.
        
    Returns:
        Clean text content as a string. Returns empty string if file type is unsupported or extraction fails.
    """
    # Check the MIME type to determine file format
    file_type = uploaded_file.type
    if file_type == "application/pdf":
        return extract_pdf_text(uploaded_file)
    elif file_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        return extract_docx_text(uploaded_file)
    else:
        # Unsupported file type
        return ""

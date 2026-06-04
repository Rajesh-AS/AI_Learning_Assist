"""
PDF Handler for the AI Learning Assistant Chatbot.
Manages PDF file reading, text extraction, cleaning, and context validation using PyPDF2.
"""
import os
import re
from typing import Dict, Any
import PyPDF2

def extract_text_from_pdf(file_path: str, max_chars: int = 100000) -> Dict[str, Any]:
    """
    Extracts and cleans text from a PDF file using PyPDF2.
    
    Args:
        file_path (str): Absolute path to the PDF file.
        max_chars (int): Maximum characters to extract to prevent prompt overflow.
        
    Returns:
        Dict[str, Any]: Extraction metrics and results.
            - "success" (bool): True if extraction was successful.
            - "text" (str): The cleaned text content of the PDF.
            - "pages" (int): Number of pages in the PDF.
            - "char_count" (int): Length of the extracted text.
            - "error" (str): Error message if success is False.
    """
    if not file_path:
        return {
            "success": False,
            "text": "",
            "pages": 0,
            "char_count": 0,
            "error": "No file path provided."
        }
        
    if not os.path.exists(file_path):
        return {
            "success": False,
            "text": "",
            "pages": 0,
            "char_count": 0,
            "error": f"File not found: {file_path}"
        }
        
    if not file_path.lower().endswith('.pdf'):
        return {
            "success": False,
            "text": "",
            "pages": 0,
            "char_count": 0,
            "error": "Invalid file format. Please upload a PDF file."
        }

    try:
        extracted_text_list = []
        page_count = 0
        total_chars = 0
        
        with open(file_path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            page_count = len(reader.pages)
            
            if page_count == 0:
                return {
                    "success": False,
                    "text": "",
                    "pages": 0,
                    "char_count": 0,
                    "error": "The uploaded PDF is empty."
                }
                
            for page_num in range(page_count):
                # Stop extracting if we have already reached the character limit
                if total_chars >= max_chars:
                    break
                    
                page = reader.pages[page_num]
                text = page.extract_text()
                
                if text:
                    # Clean up text a bit (excessive spaces, carriage returns)
                    text = re.sub(r'\r\n|\r', '\n', text)
                    # Limit characters on the page if it exceeds remaining limit
                    remaining_limit = max_chars - total_chars
                    if len(text) > remaining_limit:
                        text = text[:remaining_limit]
                    
                    extracted_text_list.append(text)
                    total_chars += len(text)
                    
        # Join extracted text segments and perform final cleaning
        full_text = "\n".join(extracted_text_list)
        full_text = re.sub(r'[ \t]+', ' ', full_text)  # collapse horizontal whitespace
        full_text = re.sub(r'\n{3,}', '\n\n', full_text)  # collapse excessive vertical space
        full_text = full_text.strip()
        
        if not full_text:
            return {
                "success": False,
                "text": "",
                "pages": page_count,
                "char_count": 0,
                "error": "No text could be extracted from this PDF. It might be scanned or image-based."
            }
            
        return {
            "success": True,
            "text": full_text,
            "pages": page_count,
            "char_count": len(full_text),
            "error": ""
        }
        
    except PyPDF2.errors.PdfReadError:
        return {
            "success": False,
            "text": "",
            "pages": 0,
            "char_count": 0,
            "error": "Failed to read PDF. The file may be corrupt or encrypted."
        }
    except Exception as e:
        return {
            "success": False,
            "text": "",
            "pages": 0,
            "char_count": 0,
            "error": f"An unexpected error occurred while reading the PDF: {str(e)}"
        }

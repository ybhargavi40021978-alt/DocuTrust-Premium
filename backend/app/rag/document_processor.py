"""
Document processing utilities for various file formats
"""
import os
import hashlib
import logging
from typing import List, Dict, Any
from datetime import datetime
import mimetypes

from ..config import Config

logger = logging.getLogger(__name__)

class DocumentProcessor:
    """Process various document formats into chunks"""
    
    def __init__(self):
        self.chunk_size = Config.CHUNK_SIZE
        self.chunk_overlap = Config.CHUNK_OVERLAP
        self.supported_extensions = {
            '.pdf': self._process_pdf,
            '.docx': self._process_docx,
            '.txt': self._process_text,
            '.md': self._process_markdown,
            '.csv': self._process_csv,
            '.xlsx': self._process_excel,
            '.pptx': self._process_pptx,
            '.html': self._process_html,
            '.json': self._process_json,
            '.xml': self._process_xml
        }
    
    def process_document(self, file_path: str, metadata: Dict = None) -> List[Dict]:
        """Process a document and return chunks"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        # Get file extension
        _, ext = os.path.splitext(file_path)
        ext = ext.lower()
        
        if ext not in self.supported_extensions:
            # Try to process as text
            try:
                return self._process_text(file_path, metadata)
            except:
                raise ValueError(f"Unsupported file type: {ext}")
        
        # Process with appropriate handler
        try:
            chunks = self.supported_extensions[ext](file_path, metadata)
            return self._chunk_document(chunks, metadata or {})
        except Exception as e:
            logger.error(f"Error processing {file_path}: {e}")
            raise
    
    def _chunk_document(self, chunks: List[str], metadata: Dict) -> List[Dict]:
        """Chunk document content"""
        processed_chunks = []
        
        for i, chunk in enumerate(chunks):
            if not chunk.strip():
                continue
                
            chunk_metadata = metadata.copy()
            chunk_metadata['chunk_index'] = i
            chunk_metadata['chunk_hash'] = hashlib.md5(chunk.encode()).hexdigest()
            
            processed_chunks.append({
                'content': chunk,
                'chunk_metadata': chunk_metadata,  # Changed from 'metadata' to 'chunk_metadata'
                'chunk_index': i
            })
        
        return processed_chunks
    
    def _process_pdf(self, file_path: str, metadata: Dict) -> List[str]:
        """Process PDF file"""
        try:
            import PyPDF2
            chunks = []
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page_num, page in enumerate(pdf_reader.pages):
                    text = page.extract_text()
                    if text.strip():
                        chunks.append(text)
            return chunks
        except ImportError:
            logger.warning("PyPDF2 not installed, falling back to text extraction")
            return self._process_text(file_path, metadata)
    
    def _process_docx(self, file_path: str, metadata: Dict) -> List[str]:
        """Process DOCX file"""
        try:
            from docx import Document
            doc = Document(file_path)
            chunks = []
            current_chunk = []
            
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    current_chunk.append(paragraph.text)
                    if len('\n'.join(current_chunk)) > self.chunk_size:
                        chunks.append('\n'.join(current_chunk))
                        current_chunk = []
            
            if current_chunk:
                chunks.append('\n'.join(current_chunk))
            
            return chunks
        except ImportError:
            logger.warning("python-docx not installed, falling back to text extraction")
            return self._process_text(file_path, metadata)
    
    def _process_text(self, file_path: str, metadata: Dict) -> List[str]:
        """Process plain text file"""
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
            content = file.read()
            # Split into paragraphs
            paragraphs = [p.strip() for p in content.split('\n\n') if p.strip()]
            return paragraphs
    
    def _process_markdown(self, file_path: str, metadata: Dict) -> List[str]:
        """Process Markdown file"""
        # Process similar to text but preserve markdown structure
        return self._process_text(file_path, metadata)
    
    def _process_csv(self, file_path: str, metadata: Dict) -> List[str]:
        """Process CSV file"""
        try:
            import csv
            chunks = []
            with open(file_path, 'r', encoding='utf-8') as file:
                csv_reader = csv.reader(file)
                header = next(csv_reader, None)
                if header:
                    chunks.append(','.join(header))
                for row in csv_reader:
                    chunks.append(','.join(row))
            return chunks
        except Exception as e:
            logger.error(f"Error processing CSV: {e}")
            return self._process_text(file_path, metadata)
    
    def _process_excel(self, file_path: str, metadata: Dict) -> List[str]:
        """Process Excel file"""
        try:
            import pandas as pd
            chunks = []
            df = pd.read_excel(file_path, sheet_name=None)
            for sheet_name, sheet_df in df.items():
                chunks.append(f"Sheet: {sheet_name}")
                chunks.append(sheet_df.to_string())
            return chunks
        except ImportError:
            logger.warning("pandas not installed, falling back to text extraction")
            return self._process_text(file_path, metadata)
    
    def _process_pptx(self, file_path: str, metadata: Dict) -> List[str]:
        """Process PowerPoint file"""
        try:
            from pptx import Presentation
            prs = Presentation(file_path)
            chunks = []
            for slide_num, slide in enumerate(prs.slides):
                slide_text = []
                for shape in slide.shapes:
                    if hasattr(shape, "text"):
                        if shape.text.strip():
                            slide_text.append(shape.text)
                if slide_text:
                    chunks.append(f"Slide {slide_num + 1}: " + ' '.join(slide_text))
            return chunks
        except ImportError:
            logger.warning("python-pptx not installed, falling back to text extraction")
            return self._process_text(file_path, metadata)
    
    def _process_html(self, file_path: str, metadata: Dict) -> List[str]:
        """Process HTML file"""
        try:
            from bs4 import BeautifulSoup
            with open(file_path, 'r', encoding='utf-8') as file:
                soup = BeautifulSoup(file, 'html.parser')
                # Remove script and style elements
                for script in soup(["script", "style"]):
                    script.decompose()
                text = soup.get_text()
                # Break into lines and remove leading/trailing space
                lines = (line.strip() for line in text.splitlines())
                # Break multi-headlines into a line each
                chunks = [line for line in lines if line]
                return chunks
        except ImportError:
            logger.warning("beautifulsoup4 not installed, falling back to text extraction")
            return self._process_text(file_path, metadata)
    
    def _process_json(self, file_path: str, metadata: Dict) -> List[str]:
        """Process JSON file"""
        try:
            import json
            with open(file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                return [json.dumps(data, indent=2)]
        except Exception as e:
            logger.error(f"Error processing JSON: {e}")
            return self._process_text(file_path, metadata)
    
    def _process_xml(self, file_path: str, metadata: Dict) -> List[str]:
        """Process XML file"""
        try:
            import xml.etree.ElementTree as ET
            tree = ET.parse(file_path)
            root = tree.getroot()
            chunks = []
            for child in root:
                chunks.append(ET.tostring(child, encoding='unicode'))
            return chunks
        except Exception as e:
            logger.error(f"Error processing XML: {e}")
            return self._process_text(file_path, metadata)
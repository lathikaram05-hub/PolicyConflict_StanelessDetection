import io
import re
from typing import Dict, Any, List
from pypdf import PdfReader
from docx import Document

class DocumentParser:
    def parse_file(self, filename: str, content: bytes) -> Dict[str, Any]:
        text = ""
        if filename.endswith(".pdf"):
            text = self._parse_pdf(content)
        elif filename.endswith(".docx"):
            text = self._parse_docx(content)
        else:
            text = content.decode("utf-8", errors="ignore")
            
        metadata = self._extract_metadata(text)
        obligations = self._extract_obligations(text)
        
        return {
            "filename": filename,
            "content_text": text,
            "metadata": metadata,
            "obligations": obligations,
            "sections": []
        }

    def _parse_pdf(self, content: bytes) -> str:
        reader = PdfReader(io.BytesIO(content))
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text

    def _parse_docx(self, content: bytes) -> str:
        doc = Document(io.BytesIO(content))
        return "\n".join([p.text for p in doc.paragraphs])

    def _extract_metadata(self, text: str) -> Dict[str, Any]:
        title_match = re.search(r"Title:\s*(.*)", text, re.IGNORECASE)
        owner_match = re.search(r"Owner:\s*(.*)", text, re.IGNORECASE)
        version_match = re.search(r"Version:\s*(.*)", text, re.IGNORECASE)
        date_match = re.search(r"Review Date:\s*(.*)", text, re.IGNORECASE)
        
        title = title_match.group(1).strip() if title_match else "Untitled Policy"
        owner = owner_match.group(1).strip() if owner_match else "Unknown"
        version = version_match.group(1).strip() if version_match else "1.0"
        date = date_match.group(1).strip() if date_match else ""
        
        tech_keywords = ["TLS", "SHA", "MD5", "FTP", "Telnet", "Windows Server", "AWS", "Azure", "Encryption"]
        found_techs = [t for t in tech_keywords if t.lower() in text.lower()]
        
        return {
            "title": title,
            "owner": owner,
            "version": version,
            "review_date": date,
            "next_review_date": "",
            "technologies": list(set(found_techs)),
            "keywords": []
        }

    def _extract_obligations(self, text: str) -> List[Dict[str, str]]:
        obligations = []
        sentences = text.split('.')
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
            lower_s = sentence.lower()
            if any(keyword in lower_s for keyword in ["must", "shall", "required to", "should", "ensure"]):
                strength = "MUST" if any(k in lower_s for k in ["must", "shall", "require"]) else "SHOULD"
                obligations.append({
                    "subject": "System/User",
                    "action": "comply",
                    "object_target": "policy requirement",
                    "scope": "Global",
                    "condition": "",
                    "strength": strength,
                    "frequency": "",
                    "original_text": sentence + "."
                })
        return obligations

parser_service = DocumentParser()

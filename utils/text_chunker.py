import re
from typing import List


class TextChunker:
    def __init__(self, max_chunk_size: int = 1000, min_chunk_size: int = 800):
        self.max_chunk_size = max_chunk_size
        self.min_chunk_size = min_chunk_size

    def chunk_text(self, text: str) -> List[str]:
        if not text or not text.strip():
            return []

        text = text.strip()
        
        if len(text) <= self.max_chunk_size:
            return [text]

        chunks = []
        current_pos = 0
        
        while current_pos < len(text):
            chunk_end = min(current_pos + self.max_chunk_size, len(text))
            
            if chunk_end >= len(text):
                chunks.append(text[current_pos:].strip())
                break
            
            chunk_text = text[current_pos:chunk_end]
            
            best_break = self._find_best_break_point(chunk_text)
            
            if best_break > self.min_chunk_size:
                actual_end = current_pos + best_break
                chunks.append(text[current_pos:actual_end].strip())
                current_pos = actual_end
            else:
                chunks.append(chunk_text.strip())
                current_pos = chunk_end
        
        return [chunk for chunk in chunks if chunk]

    def _find_best_break_point(self, text: str) -> int:
        paragraph_breaks = [m.end() for m in re.finditer(r'\n\n+', text)]
        if paragraph_breaks:
            return max(paragraph_breaks)
        
        sentence_breaks = [m.end() for m in re.finditer(r'[.!?]\s+', text)]
        if sentence_breaks:
            return max(sentence_breaks)
        
        clause_breaks = [m.end() for m in re.finditer(r'[,;:]\s+', text)]
        if clause_breaks:
            return max(clause_breaks)
        
        space_breaks = [m.end() for m in re.finditer(r'\s+', text)]
        if space_breaks:
            return max(space_breaks)
        
        return len(text)

    def add_natural_pauses(self, text: str) -> str:
        text = re.sub(r'\n\n+', '. ... ', text)
        text = re.sub(r'([.!?])\s+', r'\1 . ', text)
        text = re.sub(r'([,;:])\s+', r'\1 , ', text)
        
        return text

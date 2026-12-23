from __future__ import annotations
import math, re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from .readers import SUPPORTED_SUFFIXES, read_document

TOKEN_RE = re.compile(r"[a-z0-9]+")
STOP = {"a","an","the","is","are","what","how","why","when","where","which","who","do","does","can","to","of","in","on","for","and","or","with","by","from","it","this","that"}

def tokens(text: str) -> list[str]:
    return [t for t in TOKEN_RE.findall(text.lower()) if t not in STOP]

@dataclass
class Chunk:
    source: str
    text: str
    vector: dict[str, float]

class AskMyDocs:
    """Retrieval-augmented generation starter.

    Retrieval uses TF-IDF cosine similarity so it runs anywhere with no API key.
    Generation is extractive for now: it returns the best supporting passage with
    a citation, or says it does not know when retrieval confidence is low.
    Later, replace `answer` generation with an LLM call that receives retrieved chunks.
    """
    def __init__(self, chunk_words: int = 90, overlap_words: int = 18, min_score: float = 0.08):
        self.chunk_words=chunk_words; self.overlap_words=overlap_words; self.min_score=min_score
        self.chunks: list[Chunk]=[]; self.idf: dict[str,float]={}

    def add_document(self, source: str, text: str) -> None:
        words=text.split(); step=max(1,self.chunk_words-self.overlap_words)
        for i in range(0,len(words),step):
            piece=' '.join(words[i:i+self.chunk_words]).strip()
            if piece: self.chunks.append(Chunk(source,piece,{}))
            if i+self.chunk_words>=len(words): break

    def add_path(self, path: str|Path) -> int:
        """Add one document file, or every supported file in a folder."""
        path=Path(path)
        if path.is_file():
            self.add_document(path.name, read_document(path))
            return 1
        count=0
        for child in sorted(path.iterdir()):
            if child.is_file() and child.suffix.lower() in SUPPORTED_SUFFIXES:
                self.add_document(child.name, read_document(child)); count+=1
        return count

    def add_folder(self, folder: str|Path) -> int:
        return self.add_path(folder)

    def build_index(self) -> None:
        df=Counter()
        for c in self.chunks: df.update(set(tokens(c.text)))
        n=max(1,len(self.chunks))
        self.idf={t:math.log((1+n)/(1+count))+1 for t,count in df.items()}
        for c in self.chunks: c.vector=self._vector(c.text)

    def _vector(self,text:str)->dict[str,float]:
        counts=Counter(tokens(text)); vec={t:(1+math.log(c))*self.idf.get(t,1.0) for t,c in counts.items()}
        norm=math.sqrt(sum(v*v for v in vec.values())) or 1.0
        return {t:v/norm for t,v in vec.items()}

    def retrieve(self,query:str,top_k:int=3)->list[tuple[float,Chunk]]:
        q=self._vector(query)
        scored=[]
        for c in self.chunks:
            score=sum(q.get(t,0)*v for t,v in c.vector.items())
            scored.append((score,c))
        return sorted(scored,key=lambda x:x[0],reverse=True)[:top_k]

    def answer(self,query:str)->dict:
        results=self.retrieve(query)
        if not results or results[0][0]<self.min_score:
            return {"answer":"I don't know based on the documents provided.","sources":[],"score":results[0][0] if results else 0.0}
        score,chunk=results[0]
        return {"answer":chunk.text,"sources":[chunk.source],"score":round(score,3),
                "retrieved":[{"source":c.source,"score":round(s,3),"text":c.text} for s,c in results]}

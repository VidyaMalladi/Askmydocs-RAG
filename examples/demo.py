import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'src'))
from askmydocs.rag import AskMyDocs
rag=AskMyDocs(); rag.add_folder(Path(__file__).parents[1]/'data/sample_docs'); rag.build_index()
for q in ['What does RAG retrieve before generation?','Which tool provides governance and lineage?','What is the capital of Mars colony?']:
    r=rag.answer(q); print('\nQ:',q,'\nA:',r['answer'],'\nSources:',r['sources'],'Score:',r['score'])

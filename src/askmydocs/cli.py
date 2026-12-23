import argparse, json
from pathlib import Path
from .rag import AskMyDocs

def main():
    p=argparse.ArgumentParser(description='Ask questions over local documents (.md, .txt, .docx, .pdf with pypdf)')
    p.add_argument('question')
    p.add_argument('--docs',default='data/sample_docs',help='a document file or a folder of documents')
    args=p.parse_args()
    rag=AskMyDocs(); rag.add_path(Path(args.docs)); rag.build_index()
    print(json.dumps(rag.answer(args.question),indent=2))
if __name__=='__main__': main()

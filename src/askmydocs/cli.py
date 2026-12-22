import argparse, json
from pathlib import Path
from .rag import AskMyDocs

def main():
    p=argparse.ArgumentParser(description='Ask questions over local Markdown documents')
    p.add_argument('question')
    p.add_argument('--docs',default='data/sample_docs')
    args=p.parse_args()
    rag=AskMyDocs(); rag.add_folder(Path(args.docs)); rag.build_index()
    print(json.dumps(rag.answer(args.question),indent=2))
if __name__=='__main__': main()

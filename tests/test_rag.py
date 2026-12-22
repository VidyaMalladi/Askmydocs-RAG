import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'src'))
from askmydocs.rag import AskMyDocs
class RagTests(unittest.TestCase):
    def setUp(self):
        self.rag=AskMyDocs(); self.rag.add_folder(Path(__file__).parents[1]/'data/sample_docs'); self.rag.build_index()
    def test_retrieves_rag_answer(self):
        r=self.rag.answer('What does RAG retrieve before generation?')
        self.assertIn('rag-basics.md',r['sources'])
    def test_unknown_question(self):
        r=self.rag.answer('What is the capital of Mars colony?')
        self.assertIn("don't know",r['answer'])
    def test_governance(self):
        r=self.rag.answer('Which tool provides governance and lineage?')
        self.assertIn('databricks-basics.md',r['sources'])
if __name__=='__main__': unittest.main()

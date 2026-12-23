import sys, tempfile, unittest, zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from askmydocs.rag import AskMyDocs
from askmydocs.readers import read_document

DOCX_XML = """<?xml version="1.0" encoding="UTF-8"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body><w:p><w:r><w:t>Oreo is an Australian Shepherd who loves the park.</w:t></w:r></w:p></w:body>
</w:document>"""


class ReaderTests(unittest.TestCase):
    def test_txt_and_docx_files_can_be_asked_about(self):
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            (folder / "notes.txt").write_text(
                "Delta Lake provides ACID transactions on a lakehouse.", encoding="utf-8"
            )
            with zipfile.ZipFile(folder / "oreo.docx", "w") as archive:
                archive.writestr("word/document.xml", DOCX_XML)

            self.assertIn("Australian Shepherd", read_document(folder / "oreo.docx"))

            rag = AskMyDocs()
            self.assertEqual(rag.add_path(folder), 2)
            rag.build_index()
            self.assertIn("oreo.docx", rag.answer("What breed is Oreo?")["sources"])
            self.assertIn("notes.txt", rag.answer("What gives ACID transactions?")["sources"])

    def test_unsupported_type_is_named_clearly(self):
        with self.assertRaisesRegex(ValueError, "Unsupported file type"):
            read_document("slides.pptx")


if __name__ == "__main__":
    unittest.main()

import unittest
from main import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_one_header_multiline_file_whitespace(self):
        markdown = """
# My Title  
some text
"""
        title = extract_title(markdown)
        self.assertEqual("My Title", title)

    def test_no_headers(self):
        markdown = """
some text
some text
"""
        try:
            title = extract_title(markdown)
        except Exception as e:
            self.assertEqual(str(e), "markdown file should start with an h1 header")

    def test_no_h1_header(self):
        markdown = """
## My Subheading
some text
"""
        try:
            title = extract_title(markdown)
        except Exception as e:
            self.assertEqual(str(e), "markdown file should start with an h1 header")

    def test_two_headers(self):
        markdown = """
# My Title
# My Second Title
some text
"""
        title = extract_title(markdown)
        self.assertEqual("My Title", title)
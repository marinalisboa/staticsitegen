import unittest
from textnode import TextNode, TextType
from inline_markdown import split_nodes_delimiter

class TestSplitNodesDelimiter(unittest.TestCase):
    def test_bold_delimiter(self):
        node = TextNode("This is text with a **bolded phrase** in the middle", TextType.TEXT)
        split_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(split_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded phrase", TextType.BOLD),
                TextNode(" in the middle", TextType.TEXT)
            ]
        )
    
    def test_code_delimiter(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        split_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(split_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT)
            ]
        )
    
    def test_bold_delimiter_with_code(self):
        node = TextNode("This is text with a **bolded phrase** and a `code block` word", TextType.TEXT)
        split_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(split_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded phrase", TextType.BOLD),
                TextNode(" and a `code block` word", TextType.TEXT)
            ]
        )

    def test_bold_delimiter_many_nodes(self):
        node1 = TextNode("This is text with a ", TextType.TEXT)
        node2 = TextNode("bolded phrase", TextType.BOLD)
        node3 = TextNode(" in the middle", TextType.TEXT)
        split_nodes = split_nodes_delimiter([node1, node2, node3], "**", TextType.BOLD)
        self.assertEqual(split_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded phrase", TextType.BOLD),
                TextNode(" in the middle", TextType.TEXT)
            ]
        )

    def test_bold_delimiter_start(self):
        node = TextNode("**Bold text in the start**, then normal text", TextType.TEXT)
        split_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(split_nodes,
            [
                TextNode("Bold text in the start", TextType.BOLD),
                TextNode(", then normal text", TextType.TEXT)
            ]
        )

    def test_bold_delimiter_end(self):
        node = TextNode("Normal text before ending in **bold text**", TextType.TEXT)
        split_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(split_nodes,
            [
                TextNode("Normal text before ending in ", TextType.TEXT),
                TextNode("bold text", TextType.BOLD)
            ]
        )
 
    def test_missing_closing_delimiter(self):
        node = TextNode("This text has **invalid Markdown syntax", TextType.TEXT)
        try:
            split_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        except Exception as e:
            print(e)
            assertEqual(e, "Invalid Markdown syntax. Closing delimiter is missing.")
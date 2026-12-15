import unittest
from block_markdown import (
    BlockType,
    markdown_to_blocks,
    block_to_block_type,
    markdown_to_html_node
)

class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_many_lines_and_whitespace(self):
        md = """
    This is **bolded** paragraph   





    - This is a list
- with items        
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "- This is a list\n- with items",
            ],
        )

class TestBlockToBlockType(unittest.TestCase):
    def test_heading_block(self):
        block = "# Big title"
        block_type = block_to_block_type(block)
        self.assertEqual(BlockType.HEADING, block_type)

    def test_heading_block_2(self):
        block = "###### Very small section"
        block_type = block_to_block_type(block)
        self.assertEqual(BlockType.HEADING, block_type)

    def test_code_block(self):
        block = "```\ndef some_function(some_parameter):\n    some_block_of_code\n    return some_result\n```"
        block_type = block_to_block_type(block)
        self.assertEqual(BlockType.CODE, block_type)

    def test_code_u_list(self):
        block = "- item 1\n- item 2\n- item 3"
        block_type = block_to_block_type(block)
        self.assertEqual(BlockType.U_LIST, block_type)

    def test_code_o_list(self):
        block = "1. item 1\n2. item 2\n3. item 3"
        block_type = block_to_block_type(block)
        self.assertEqual(BlockType.O_LIST, block_type)

    def test_code_paragraph(self):
        block = "This is a paragraph of text. It has some **bold** and _italic_ words inside of it."
        block_type = block_to_block_type(block)
        self.assertEqual(BlockType.PARAGRAPH, block_type)

    def test_wrong_heading_block(self):
        block = "Text # Big title"
        block_type = block_to_block_type(block)
        self.assertEqual(BlockType.PARAGRAPH, block_type)

    def test_wrong_code_block(self):
        block = "```\ndef some_function(some_parameter):\n    some_block_of_code\n    return some_result"
        block_type = block_to_block_type(block)
        self.assertEqual(BlockType.PARAGRAPH, block_type)

    def test_code_wrong_u_list(self):
        block = "- item 1\n item 2\n- item 3"
        block_type = block_to_block_type(block)
        self.assertEqual(BlockType.PARAGRAPH, block_type)

    def test_code_wrong_o_list(self):
        block = "1. item 1\n3. item 2\n2. item 3"
        block_type = block_to_block_type(block)
        self.assertEqual(BlockType.PARAGRAPH, block_type)
        


class TestMarkdownToHTMLNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph\ntext in a p\ntag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff</code></pre></div>",
        )

    def test_quote(self):
        md = """
> Roses are red
> Violets are blue
> Sugar is sweet
> And so are you
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>Roses are red\nViolets are blue\nSugar is sweet\nAnd so are you</blockquote></div>"
        )

    def test_unordered_list(self):
        md = """
- Roses are red
- Violets are blue
- Sugar is sweet
- And so are you
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>Roses are red</li><li>Violets are blue</li><li>Sugar is sweet</li><li>And so are you</li></ul></div>"
        )

    def test_ordered_list(self):
        md = """
1. Roses are red
2. Violets are blue
3. Sugar is sweet
4. And so are you
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>Roses are red</li><li>Violets are blue</li><li>Sugar is sweet</li><li>And so are you</li></ol></div>"
        )
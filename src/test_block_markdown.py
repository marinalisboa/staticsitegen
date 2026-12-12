import unittest
from block_markdown import BlockType, markdown_to_blocks, block_to_block_type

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


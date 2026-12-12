import re
from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    U_LIST = "unordered_list"
    O_LIST = "ordered_list"

def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    cleaned_blocks = []
    for i in range(0, len(blocks)):
        if blocks[i]:
            cleaned_blocks.append(blocks[i].strip())
    return cleaned_blocks

def block_to_block_type(markdown_block: str) -> BlockType:
    match = re.match(r"#{1,6} ", markdown_block)
    if match:
        return BlockType.HEADING
    
    if markdown_block[:4] == "```\n" and markdown_block[-1:-5:-1] == "```\n":
        return BlockType.CODE

    split_lines = markdown_block.split("\n")
    quote_block = True
    u_list_block = True
    for line in split_lines:
        if not re.match(r">", line):
            quote_block = False
        if not re.match(r"- ", line):
            u_list_block = False

    if quote_block == True:
        return BlockType.QUOTE

    if u_list_block == True:
        return BlockType.U_LIST

    o_list_block = True
    for i in range(len(split_lines)):
        pattern = rf"{i + 1}. "
        if not re.match(pattern, split_lines[i]):
            o_list_block = False
    if o_list_block == True:
        return BlockType.O_LIST

    return BlockType.PARAGRAPH



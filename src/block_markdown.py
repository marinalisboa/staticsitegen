from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph""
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
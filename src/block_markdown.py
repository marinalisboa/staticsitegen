import re
from enum import Enum
from htmlnode import HTMLNode, ParentNode, LeafNode
from inline_markdown import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node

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

def text_to_children(text: str) -> list[HTMLNode]:
    text_nodes: list[TextNode] = text_to_textnodes(text)
    leaf_nodes: list[LeafNode] = list(map(text_node_to_html_node, text_nodes))
    return leaf_nodes

def markdown_to_html_node(markdown: str) -> ParentNode: 
    blocks = markdown_to_blocks(markdown)
    html_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        match block_type:
            case BlockType.PARAGRAPH:
                html_nodes.append(ParentNode("p", text_to_children(block)))

            case BlockType.HEADING:
                markdown_prefix, markdown_inline = block.split(" ", maxsplit=1)
                tag = "h" + str(len(markdown_prefix))
                html_nodes.append(ParentNode(tag, text_to_children(markdown_inline)))

            case BlockType.CODE:
                code_text: str = block.split("```")[1]
                code_text = code_text.strip()
                code_node: TextNode = TextNode(code_text, TextType.CODE)
                child_node: LeafNode = text_node_to_html_node(code_node)
                html_nodes.append(ParentNode("pre", [child_node]))

            case BlockType.QUOTE:
                quote_lines = block.split(">")
                quote_lines = list(map(lambda line: line.lstrip(), quote_lines))
                quote = "".join(quote_lines)
                html_nodes.append(ParentNode("blockquote", text_to_children(quote)))
                
            case BlockType.U_LIST:
                u_list_lines = block.split("\n")
                u_list_lines = list(map(lambda line: line.split("- ", maxsplit=1)[1], u_list_lines))
                u_list_nodes = list(map(lambda line: ParentNode("li", text_to_children(line)), u_list_lines))
                html_nodes.append(ParentNode("ul", u_list_nodes))

            case BlockType.O_LIST:
                o_list_lines = block.split("\n")
                o_list_lines = list(map(lambda line: line.split(" ", maxsplit=1)[1], o_list_lines))
                o_list_nodes = list(map(lambda line: ParentNode("li", text_to_children(line)), o_list_lines))
                html_nodes.append(ParentNode("ol", o_list_nodes))

            case _:
                raise Exception("unknown block type")

    return ParentNode("div", html_nodes)
        
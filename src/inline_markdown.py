import re
from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type == TextType.TEXT:
            counter = 0
            for char in node.text:
                if char == delimiter:
                    counter += 1
            if counter % 2 != 0:
                raise Exception("Invalid Markdown syntax. Closing delimiter is missing.")
            split_nodes = node.text.split(delimiter)
            for i in range(len(split_nodes)):
                if i % 2 == 0:
                    if split_nodes[i]:
                        new_nodes.append(TextNode(split_nodes[i], TextType.TEXT))
                else:
                    new_nodes.append(TextNode(split_nodes[i], text_type))
        else:
            new_nodes.append(node)
    return new_nodes


def extract_markdown_images(text: str) -> list[tuple[str]]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text: str) -> list[tuple[str]]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type == TextType.TEXT:
            matches = extract_markdown_images(node.text)
            if matches:
                node_text_to_split = node.text
                for (alt, link) in matches:
                    delimiter: str = "![" + alt + "](" + link + ")"
                    split_nodes = node_text_to_split.split(delimiter, maxsplit=1)
                    if split_nodes[0]:
                        new_nodes.append(TextNode(split_nodes[0], TextType.TEXT))
                    new_nodes.append(TextNode(alt, TextType.IMAGE, link))
                    node_text_to_split = split_nodes[1]
                if node_text_to_split:
                    new_nodes.append(TextNode(node_text_to_split, TextType.TEXT))
            else:
                new_nodes.append(node)
        else:
            new_nodes.append(node)
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type == TextType.TEXT:
            matches = extract_markdown_links(node.text)
            if matches:
                node_text_to_split = node.text
                for (anchor, link) in matches:
                    delimiter: str = "[" + anchor + "](" + link + ")"
                    split_nodes = node_text_to_split.split(delimiter, maxsplit=1)
                    if split_nodes[0]:
                        new_nodes.append(TextNode(split_nodes[0], TextType.TEXT))
                    new_nodes.append(TextNode(anchor, TextType.LINK, link))
                    node_text_to_split = split_nodes[1]
                if node_text_to_split:
                    new_nodes.append(TextNode(node_text_to_split, TextType.TEXT))
            else:
                new_nodes.append(node)
        else:
            new_nodes.append(node)
    return new_nodes

def text_to_textnodes(text: str) -> list[TextNode]:
    initial_node = TextNode(text, TextType.TEXT)
    split_nodes_1 = split_nodes_delimiter([initial_node], "**", TextType.BOLD)
    split_nodes_2 = split_nodes_delimiter(split_nodes_1, "_", TextType.ITALIC)
    split_nodes_3 = split_nodes_delimiter(split_nodes_2, "`", TextType.CODE)
    split_nodes_4 = split_nodes_image(split_nodes_3)
    split_nodes_5 = split_nodes_link(split_nodes_4)
    return split_nodes_5

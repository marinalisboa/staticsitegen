import unittest
from textnode import TextNode, TextType, text_node_to_html_node, split_nodes_delimiter

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq_type(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.TEXT)
        self.assertNotEqual(node, node2)

    def test_not_eq_text(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node with different text", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_eq_url(self):
        node = TextNode("This is a text node", TextType.TEXT, "http://www.example.com")
        node2 = TextNode("This is a text node", TextType.TEXT, "http://www.example.com")
        self.assertEqual(node, node2)

    def test_not_eq_url(self):
        node = TextNode("This is a text node", TextType.LINK, "http://www.example.com")
        node2 = TextNode("This is a text node", TextType.LINK, "https://www.example.com")
        self.assertNotEqual(node, node2)

    def test_repr(self):
        node = TextNode("This is a text node", TextType.ITALIC, "http://www.example.com")
        self.assertEqual("TextNode(This is a text node, italic, http://www.example.com)", repr(node))

    
    def test_plain_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
        self.assertEqual(html_node.props, None)

    def test_bold_text(self):
        node = TextNode("This is a bold text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a bold text node")
        self.assertEqual(html_node.props, None)

    def test_italic_text(self):
        node = TextNode("This is an italic text node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is an italic text node")
        self.assertEqual(html_node.props, None)
    
    def test_code_text(self):
        node = TextNode("<This is some code>", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "<This is some code>")
        self.assertEqual(html_node.props, None)

    def test_link(self):
        node = TextNode("Click me", TextType.LINK, "www.bootdev.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Click me")
        self.assertEqual(html_node.props, {"href": "www.bootdev.com"})

    def test_image(self):
        node = TextNode("This is an image", TextType.IMAGE, "www.bootdev.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "www.bootdev.com", "alt": "This is an image"})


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

    

if __name__ == "__main__":
    unittest.main()
    

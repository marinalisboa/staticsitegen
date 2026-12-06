import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html_none(self):
        node = HTMLNode("p", "This is an HTML node")
        self.assertEqual("", node.props_to_html())

    def test_props_to_html_href(self):
        node = HTMLNode("p", "This is a child HTML node")
        node2 = HTMLNode("p", "This is an HTML node", [node], {"href": "https://www.google.com"})
        self.assertEqual(' href="https://www.google.com"', node2.props_to_html())

    def test_props_to_html_href_target(self):
        node = HTMLNode(None, None, None, {"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(' href="https://www.google.com" target="_blank"', node.props_to_html())

    def test_repr(self):
        node2 = HTMLNode("p", "This is an HTML node", None, {"href": "https://www.google.com", "target": "_blank"})
        correct_repr =f"HTMLNode(tag: p, value: This is an HTML node, children: None, props: {{'href': 'https://www.google.com', 'target': '_blank'}})"
        self.assertEqual(correct_repr, repr(node2))


    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "This is a link", {"href": "https://www.bootdev.com", "target": "_blank"})
        correct_html = f'<a href="https://www.bootdev.com" target="_blank">This is a link</a>'

    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!")

    def test_leaf_repr(self):
        node = LeafNode("a", "This is a link", {"href": "https://www.bootdev.com"})
        correct_repr = f"LeafNode(tag: a, value: This is a link, props: {{'href': 'https://www.bootdev.com'}})"
        self.assertEqual(repr(node), correct_repr)


    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
    
    def test_to_html_many_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>"
        )

    


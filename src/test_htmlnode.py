import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html_none(self):
        node = HTMLNode("p", "This is an HTML node.")
        self.assertEqual("", node.props_to_html())
    def test_props_to_html_href(self):
        node = HTMLNode("p", "This is an HTML node.")
        node2 = HTMLNode("p", "This is an HTML node", [node], {"href": "https://www.google.com"})
        self.assertEqual(' href="https://www.google.com"', node2.props_to_html())
    def test_props_to_html_href_target(self):
        node = HTMLNode(None, None, None, {"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(' href="https://www.google.com" target="_blank"', node.props_to_html())

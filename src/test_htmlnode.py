import unittest
from htmlnode import HTMLNode

class TestHtmlNode(unittest.TestCase):
    def test_nil_props_to_html(self):
        node = HTMLNode("a", "some text")
        self.assertEqual("", node.props_to_html())

    def test_empty_props_to_html(self):
        node = HTMLNode("a", "some text", None, {})
        self.assertEqual("", node.props_to_html())

    def test_props_to_html(self):
        node = HTMLNode("a", "some text", None, {"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(node.props_to_html(), 'href="https://www.google.com" target="_blank"')

if __name__ == "__main__":
    unittest.main()

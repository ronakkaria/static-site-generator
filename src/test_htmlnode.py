import unittest
from htmlnode import HTMLNode
from leafnode import LeafNode
from parentnode import ParentNode

class TestHtmlNode(unittest.TestCase):
    def test_nil_props_to_html(self):
        node = HTMLNode("a", "some text")
        self.assertEqual("", node.props_to_html())

    def test_empty_props_to_html(self):
        node = HTMLNode("a", "some text", None, {})
        self.assertEqual("", node.props_to_html())

    def test_props_to_html(self):
        node = HTMLNode("a", "some text", None, {"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(node.props_to_html(), ' href="https://www.google.com" target="_blank"')


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello world!")
        self.assertEqual(node.to_html(), "<p>Hello world!</p>")

    def test_leaf_html_nil(self):
        node = LeafNode(None, "Hello")
        self.assertEqual(node.to_html(), "Hello")

    def test_leaf_html_with_props(self):
        node = LeafNode("div", "Hello, man", {"onClick": "() => {}"})
        self.assertEqual(node.to_html(), '<div onClick="() => {}">Hello, man</div>')


class TestParentNode(unittest.TestCase):
    def test_parent_node_to_html(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                ParentNode("a", [LeafNode(None, "Some link")], props={"href": "www.google.com"})
            ]
        )
        self.assertEqual(node.to_html(), '<p><b>Bold text</b>Normal text<i>italic text</i><a href="www.google.com">Some link</a></p>')

if __name__ == "__main__":
    unittest.main()

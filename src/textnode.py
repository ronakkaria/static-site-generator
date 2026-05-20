from enum import Enum
from leafnode import LeafNode
import re

class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"

class TextNode:
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        return (
            self.text == other.text
            and self.text_type == other.text_type
            and self.url == other.url
        )

    def to_html_node(self):
        tag = None
        props = {}
        value = self.text or ""
        match self.text_type:
            case TextType.TEXT:
                tag = None
            case TextType.BOLD:
                tag = "b"
            case TextType.ITALIC:
                tag = "i"
            case TextType.CODE:
                tag = "code"
            case TextType.LINK:
                tag = "a"
                props["href"] = self.url
            case TextType.IMAGE:
                tag = "img"
                props["src"] = self.url
                props["alt"] = self.text
                value = ""

        return LeafNode(tag, value, props)

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"



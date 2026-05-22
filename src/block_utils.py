from enum import Enum
from parentnode import ParentNode
from leafnode import LeafNode
from textnode import TextNode, TextType
from text_utils import text_to_htmlnodes
import re

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown):
    return list(filter(lambda y: y != "", map(lambda x: x.strip(), markdown.split('\n\n'))))


def block_to_block_type(block_text):
    if re.match(r'^#{1,6}\s', block_text):
        return BlockType.HEADING

    if len(block_text) > 7:
        if block_text[0:4] == "```\n" and block_text[-3:] == "```":
            return BlockType.CODE

    lines_in_block = block_text.split("\n")

    quote_lines = list(filter(lambda line: re.match(r'^>', line), lines_in_block))
    if len(quote_lines) == len(lines_in_block):
        return BlockType.QUOTE

    unordered_list_lines = list(filter(lambda line: re.match(r'^-\s', line), lines_in_block))
    if len(unordered_list_lines) == len(lines_in_block):
        return BlockType.UNORDERED_LIST

    ordered_lines = list(filter(lambda line: re.match(r'^\d+\.\s', line), lines_in_block))
    if len(ordered_lines) == len(lines_in_block):
        line_numbers = list(map(lambda line: re.findall(r'^(\d+)\.\s', line)[0], lines_in_block))
        needed_line_numbers = [str(i) for i in range(1, len(line_numbers) + 1)]
        if "".join(line_numbers) == "".join(needed_line_numbers):
            return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH




def block_to_html_node(block_text):
    block_type = block_to_block_type(block_text)

    match block_type:
        case BlockType.PARAGRAPH:
            return ParentNode('p', text_to_htmlnodes(block_text.replace('\n', ' ')))
        case BlockType.HEADING:
            heading_number = len(re.findall(r'^#*', block_text.split('\n')[0])[0])
            return ParentNode(f'h{heading_number}', text_to_htmlnodes(block_text[heading_number + 1:]))
        case BlockType.CODE:
            return ParentNode('pre', [LeafNode('code', block_text[4:-3])])
        case BlockType.QUOTE:
            lines = block_text.split('\n')
            quote = " ".join([l.lstrip('>').strip() for l in lines])
            children = text_to_htmlnodes(quote)
            return ParentNode('blockquote', children)
        case BlockType.UNORDERED_LIST:
            children = [ParentNode('li', text_to_htmlnodes(line[2:])) for line in block_text.split('\n')]
            return ParentNode('ul', children)
        case BlockType.ORDERED_LIST:
            children = [ParentNode('li', text_to_htmlnodes(re.sub(r'^\d+\.\s', '', line))) for line in block_text.split('\n')]
            return ParentNode('ol', children)



def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)

    return ParentNode('div', [block_to_html_node(block) for block in blocks])


def extract_title(markdown):
    lines = markdown.split('\n')
    title = None
    for line in lines:
        if len(line) > 0 and line.startswith('# '):
            title = line[2:].strip()
    if title is None:
        raise Exception("no title in the markdown")

    return title

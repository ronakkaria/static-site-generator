from enum import Enum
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



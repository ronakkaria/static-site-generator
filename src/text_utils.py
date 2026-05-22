import re
from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT or delimiter not in node.text:
            new_nodes.append(node)
            continue

        if node.text.count(delimiter) % 2 == 1:
            raise Exception(f'invalid markdown syntax, no closing "{delimiter}" found')

        for index, sub in enumerate(node.text.split(delimiter)):
            is_delimited = index % 2 == 1
            if not sub: continue
            new_nodes.append(TextNode(sub, text_type if is_delimited else TextType.TEXT))

    return new_nodes

markdown_image_regex = r'!\[([^\[\]]*)\]\(([^\(\)]*)\)'
markdown_link_regex = r'(?<!\!)\[([^\[\]]*)\]\(([^\(\)]*)\)'

def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        
        split = re.split(markdown_image_regex, node.text)
        for index, item in enumerate(split):
            if not item: continue
            if index % 3 == 2: continue
            if index % 3 == 1:
                new_nodes.append(TextNode(item, TextType.IMAGE, split[index+1]))
            else:
                new_nodes.append(TextNode(item, TextType.TEXT))

    return new_nodes


def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        split = re.split(markdown_link_regex, node.text)
        for index, item in enumerate(split):
            if not item: continue
            if index % 3 == 2: continue
            if index % 3 == 1:
                new_nodes.append(TextNode(item, TextType.LINK, split[index+1]))
            else:
                new_nodes.append(TextNode(item, TextType.TEXT))

    return new_nodes



def extract_markdown_images(text):
    return re.findall(markdown_image_regex, text)

def extract_markdown_links(text):
    return re.findall(markdown_link_regex, text)


def text_to_textnodes(text):
    node = TextNode(text, TextType.TEXT)
    new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
    new_nodes = split_nodes_delimiter(new_nodes, "_", TextType.ITALIC)
    new_nodes = split_nodes_delimiter(new_nodes, "`", TextType.CODE)
    new_nodes = split_nodes_link(new_nodes)
    new_nodes = split_nodes_image(new_nodes)

    return new_nodes

def text_to_htmlnodes(text):
    nodes = text_to_textnodes(text)
    html_nodes = []
    for node in nodes:
        html_nodes.append(node.to_html_node())
    return html_nodes


import unittest
from block_utils import markdown_to_blocks, block_to_block_type, BlockType, block_to_html_node, markdown_to_html_node, extract_title
from parentnode import ParentNode
from leafnode import LeafNode


class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items"
            ]
        )


class TestBlockToBlockType(unittest.TestCase):
    def test_block_to_block_type(self):
        block_type = block_to_block_type("### Something in the air")
        self.assertEqual(block_type, BlockType.HEADING)

        block_type = block_to_block_type("######Something inthe air")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

        block_type = block_to_block_type("###### Something inthe air")
        self.assertEqual(block_type, BlockType.HEADING)

        block_type = block_to_block_type("######### Something int he air")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

        block_type = block_to_block_type("```\nsome code```")
        self.assertEqual(block_type, BlockType.CODE)

        block_type = block_to_block_type("````\nsome not code```")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

        block_type = block_to_block_type("```\nsome not code``")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

        block_type = block_to_block_type("```some not code```")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

        block_type = block_to_block_type(">some quot\n> some more quote\n>another one")
        self.assertEqual(block_type, BlockType.QUOTE)

        block_type = block_to_block_type(">some quote\n-some non quote\n> another one")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

        block_type = block_to_block_type("-some\n-non\n-list")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

        block_type = block_to_block_type("- some\n-   non\n- list")
        self.assertEqual(block_type, BlockType.UNORDERED_LIST)

        block_type = block_to_block_type("1.some\n2.non\n3.list")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

        block_type = block_to_block_type("1. some\n2.    list\n3. again")
        self.assertEqual(block_type, BlockType.ORDERED_LIST)

        block_type = block_to_block_type("1. som\n\3. non\2. list")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

        block_type = block_to_block_type("1.some\n3. non\n4. list")
        self.assertEqual(block_type, BlockType.PARAGRAPH)


class TestBlockToHtmlNode(unittest.TestCase):
    def test_block_to_html(self):
        block = '### something **in** the air' 
        self.assertEqual(
            ParentNode('h3', [
                LeafNode(None, 'something '),
                LeafNode('b', 'in'),
                LeafNode(None, ' the air')
            ]),
            block_to_html_node(block)
        )

        block = '1. something\n2. in\n3. **the** air'
        html = block_to_html_node(block).to_html()
        self.assertEqual(html, "<ol><li>something</li><li>in</li><li><b>the</b> air</li></ol>")

    def test_md_to_html(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        html = markdown_to_html_node(md).to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>" 
        )

        md = """
- This is a list
- with items
- and _more_ items

1. This is an `ordered` list
2. with items
3. and more items

"""

        html = markdown_to_html_node(md).to_html()
        self.assertEqual(
            html,
            "<div><ul><li>This is a list</li><li>with items</li><li>and <i>more</i> items</li></ul><ol><li>This is an <code>ordered</code> list</li><li>with items</li><li>and more items</li></ol></div>",
        )


        md = """
> This is a
> blockquote block

this is paragraph text

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a blockquote block</blockquote><p>this is paragraph text</p></div>",
        )

        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )


class TestExtractTitle(unittest.TestCase):
    def test_extract_title_error(self):
        md = "see\n## something is wrong"
        with self.assertRaises(Exception):
            extract_title(md)

        md ="see\n# something is right "
        title = extract_title(md)
        self.assertEqual(title, "something is right")



if __name__ == "__main__":
    unittest.main()



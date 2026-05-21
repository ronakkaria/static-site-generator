import unittest
from block_utils import markdown_to_blocks, block_to_block_type, BlockType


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



if __name__ == "__main__":
    unittest.main()



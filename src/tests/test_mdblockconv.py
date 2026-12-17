import unittest
from src.mdblockconversion import markdown_to_blocks, block_to_block_type, BlockType
from src.mdinlineconversion import text_to_textnodes,split_nodes_image,split_nodes_link,split_nodes_delimiter,extract_markdown_images,extract_markdown_links
from src.textnode import TextNode, TextType

class TestBlockToBlockType(unittest.TestCase):

    # --- Standard cases: one per block type ---

    def test_heading(self):
        block = "### This is a heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_code(self):
        block = '```\ndef hello():\n    print("hi")\n```'
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_quote(self):
        block = "> This is a quote\n> spanning multiple lines"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_ordered_list(self):
        block = "1. first item\n2. second item\n3. third item"
        self.assertEqual(block_to_block_type(block), BlockType.ORDLIST)

    def test_unordered_list(self):
        block = "- first item\n- second item\n- third item"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDLIST)

    def test_paragraph(self):
        block = "This is just a normal paragraph with no special markers."
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    # --- Messy / edge cases ---

    def test_heading_too_many_hashes_is_paragraph(self):
        # 7 hashes exceeds the {1,6} limit
        block = "####### Not a heading"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_heading_without_space_is_paragraph(self):
        # "#heading" has no space after the hashes
        block = "#not a heading"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_out_of_order_is_paragraph(self):
        # numbering must start at 1 and increment by 1
        block = "1. first\n2. second\n4. skipped three"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_mixed_quote_and_paragraph_is_paragraph(self):
        # one line is a quote, one is not → not a pure quote block
        block = "> quote line\nnot a quote line"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)



class TestMarkdownBlocksConversion(unittest.TestCase):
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
            "- This is a list\n- with items",
        ],
    )

    def test_markdown_to_blocks_empty_string(self):
        md = ""
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, [])

    def test_markdown_to_blocks_whitespace_only(self):
        md = "   \n\n   \n\n  "
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, [])

    def test_markdown_to_blocks_single_paragraph(self):
        md = "Just one paragraph with no blank lines."
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["Just one paragraph with no blank lines."])

    def test_markdown_to_blocks_multiple_blank_lines_between_blocks(self):
        md = """
First paragraph


Second paragraph



Third paragraph
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "First paragraph",
                "Second paragraph",
                "Third paragraph",
            ],
        )

    def test_markdown_to_blocks_strips_leading_and_trailing_whitespace(self):
        md = """
   This paragraph has leading and trailing spaces.   

\tAnother paragraph with a tab indent.\t
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This paragraph has leading and trailing spaces.",
                "Another paragraph with a tab indent.",
            ],
        )

    def test_markdown_to_blocks_preserves_internal_newlines(self):
        md = """
Line one
Line two
Line three

Another block
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "Line one\nLine two\nLine three",
                "Another block",
            ],
        )

    def test_markdown_to_blocks_headings_and_lists(self):
        md = """
# Heading 1

## Heading 2

- item one
- item two
- item three

1. first
2. second

> A blockquote
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "# Heading 1",
                "## Heading 2",
                "- item one\n- item two\n- item three",
                "1. first\n2. second",
                "> A blockquote",
            ],
        )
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
                "- This is a list\n- with items",
            ],
        )

if __name__ == "__main__":
    unittest.main()
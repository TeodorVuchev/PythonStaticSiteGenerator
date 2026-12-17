import unittest
from src.mdblockconversion import markdown_to_blocks
from src.mdinlineconversion import text_to_textnodes,split_nodes_image,split_nodes_link,split_nodes_delimiter,extract_markdown_images,extract_markdown_links
from src.textnode import TextNode, TextType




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

class TestMarkdownToTextNodes(unittest.TestCase):

    def test_plain_text_only(self):
        """Plain text with no markdown returns a single TEXT node."""
        result = text_to_textnodes("This is just plain text.")
        expected = [
            TextNode("This is just plain text.", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_bold_text(self):
        """Text with a bold segment splits into TEXT, BOLD, TEXT."""
        result = text_to_textnodes("Hello **world**, how are you?")
        expected = [
            TextNode("Hello ", TextType.TEXT),
            TextNode("world", TextType.BOLD),
            TextNode(", how are you?", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_italic_text(self):
        """Text with an italic segment splits into TEXT, ITALIC, TEXT."""
        result = text_to_textnodes("This is _very_ important.")
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("very", TextType.ITALIC),
            TextNode(" important.", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_code_text(self):
        """Text with a code segment splits into TEXT, CODE, TEXT."""
        result = text_to_textnodes("Run `print('hi')` now.")
        expected = [
            TextNode("Run ", TextType.TEXT),
            TextNode("print('hi')", TextType.CODE),
            TextNode(" now.", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_link_and_image(self):
        """Text with a link and an image splits into the correct node types."""
        result = text_to_textnodes(
            "Click [here](https://example.com) and see ![alt](https://img.com/pic.png)"
        )
        expected = [
            TextNode("Click ", TextType.TEXT),
            TextNode("here", TextType.LINK, "https://example.com"),
            TextNode(" and see ", TextType.TEXT),
            TextNode("alt", TextType.IMAGE, "https://img.com/pic.png"),
        ]
        self.assertEqual(result, expected)

    def test_mixed_bold_italic_code(self):
        """A messy string mixing bold, italic, and code in one line."""
        result = text_to_textnodes(
            "Start _italic_ then **bold** and `code` plus **more bold** at the end."
        )
        expected = [
            TextNode("Start ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" then ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" plus ", TextType.TEXT),
            TextNode("more bold", TextType.BOLD),
            TextNode(" at the end.", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_mixed_all_inline_types(self):
        """A messy string combining link, image, bold, italic, and code."""
        result = text_to_textnodes(
            "See [docs](https://docs.com) for _details_, then ![logo](https://img.com/logo.png) "
            "and **bold** with `x = 1` at the end."
        )
        expected = [
            TextNode("See ", TextType.TEXT),
            TextNode("docs", TextType.LINK, "https://docs.com"),
            TextNode(" for ", TextType.TEXT),
            TextNode("details", TextType.ITALIC),
            TextNode(", then ", TextType.TEXT),
            TextNode("logo", TextType.IMAGE, "https://img.com/logo.png"),
            TextNode(" and ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" with ", TextType.TEXT),
            TextNode("x = 1", TextType.CODE),
            TextNode(" at the end.", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

class TestInlineMarkdownConversionFunctions(unittest.TestCase):
    def test_delim_code(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_delim_bold(self):
        node = TextNode("This is text with a **bold block** word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bold block", TextType.BOLD),
                TextNode(" word", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_delim_italic(self):
        node = TextNode("This is text with a _italic block_ word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("italic block", TextType.ITALIC),
                TextNode(" word", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_delim_bold_and_code(self):
        node = TextNode("This is **text** with a `block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        new_nodes = split_nodes_delimiter(new_nodes, "`", TextType.CODE)
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with a ", TextType.TEXT),
                TextNode("block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_extract_markdown_images_basic(self):
        text = "![alt text](https://example.com/image.png)"
        assert extract_markdown_images(text) == [("alt text", "https://example.com/image.png")]

    def test_extract_markdown_images_multiple(self):
        text = "Here ![cat](cat.jpg) and ![dog](dog.jpg) are images."
        assert extract_markdown_images(text) == [
            ("cat", "cat.jpg"),
            ("dog", "dog.jpg"),
        ]

    def test_extract_markdown_images_none_present(self):
        text = "This has [a link](https://example.com) but no images."
        assert extract_markdown_images(text) == []

    def test_extract_markdown_links_basic(self):
        text = "[click here](https://example.com)"
        assert extract_markdown_links(text) == [("click here", "https://example.com")]

    def test_extract_markdown_links_multiple(self):
        text = "See [docs](docs.com) and [blog](blog.com) for more."
        assert extract_markdown_links(text) == [
            ("docs", "docs.com"),
            ("blog", "blog.com"),
        ]

    def test_extract_markdown_links_ignores_images(self):
        text = "![an image](img.png) and [a link](site.com)"
        assert extract_markdown_links(text) == [("a link", "site.com")]

    def test_split_nodes_image_single_image(self):
        node = TextNode("Look ![cat](cat.png) here", TextType.TEXT)
        result = split_nodes_image([node])
        self.assertEqual(result, [
            TextNode("Look ", TextType.TEXT),
            TextNode("cat", TextType.IMAGE, "cat.png"),
            TextNode(" here", TextType.TEXT),
        ])

    def test_split_nodes_image_no_images(self):
        node = TextNode("Just plain text", TextType.TEXT)
        result = split_nodes_image([node])
        self.assertEqual(result, [node])

    def test_split_nodes_image_non_text_node_passthrough(self):
        image_node = TextNode("cat", TextType.IMAGE, "cat.png")
        link_node = TextNode("docs", TextType.LINK, "docs.com")
        result = split_nodes_image([image_node, link_node])
        self.assertEqual(result, [image_node, link_node])

    def test_split_nodes_link_single_link(self):
        node = TextNode("Read [docs](docs.com) now", TextType.TEXT)
        result = split_nodes_link([node])
        self.assertEqual(result, [
            TextNode("Read ", TextType.TEXT),
            TextNode("docs", TextType.LINK, "docs.com"),
            TextNode(" now", TextType.TEXT),
        ])

    def test_split_nodes_link_ignores_images(self):
        node = TextNode("![cat](cat.png) and [docs](docs.com)", TextType.TEXT)
        result = split_nodes_link([node])
        self.assertEqual(result, [
            TextNode("![cat](cat.png) and ", TextType.TEXT),
            TextNode("docs", TextType.LINK, "docs.com"),
        ])

    def test_split_nodes_link_multiple_links(self):
        node = TextNode("[a](a.com) middle [b](b.com)", TextType.TEXT)
        result = split_nodes_link([node])
        self.assertEqual(result, [
            TextNode("a", TextType.LINK, "a.com"),
            TextNode(" middle ", TextType.TEXT),
            TextNode("b", TextType.LINK, "b.com"),
        ])
if __name__ == "__main__":
    unittest.main()
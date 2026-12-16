import unittest
from src.mdconversion import split_nodes_image,split_nodes_link,split_nodes_delimiter,extract_markdown_images,extract_markdown_links
from src.textnode import TextNode, TextType


class TestInlineMarkdown(unittest.TestCase):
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
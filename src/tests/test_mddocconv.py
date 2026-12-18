import unittest
from src.htmlnode import HTMLNode
from src.mddocumentconversion import markdown_to_html_node

class markdown_document_conversion(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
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

    def test_headings(self):
        md = """
# Heading 1

## Heading 2

### Heading 3

#### Heading 4

##### Heading 5

###### Heading 6
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Heading 1</h1><h2>Heading 2</h2><h3>Heading 3</h3>"
            "<h4>Heading 4</h4><h5>Heading 5</h5><h6>Heading 6</h6></div>",
        )

    def test_heading_with_inline_formatting(self):
        md = """
## A **bold** and _italic_ heading with `code`
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h2>A <b>bold</b> and <i>italic</i> heading with <code>code</code></h2></div>",
        )

    def test_unordered_list(self):
        md = """
- first item
- second item with _italic_
- third item with **bold**
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>first item</li>"
            "<li>second item with <i>italic</i></li>"
            "<li>third item with <b>bold</b></li></ul></div>",
        )

    def test_ordered_list(self):
        md = """
1. first item
2. second item with `code`
3. third item with **bold**
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>first item</li>"
            "<li>second item with <code>code</code></li>"
            "<li>third item with <b>bold</b></li></ol></div>",
        )

    def test_blockquote(self):
        md = """
> This is a quote
> with multiple lines
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a quote with multiple lines</blockquote></div>",
        )

    def test_blockquote_with_inline_formatting(self):
        md = """
> A quote with **bold** and _italic_ and `code`
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>A quote with <b>bold</b> and <i>italic</i> and <code>code</code></blockquote></div>",
        )

    def test_mixed_blocks(self):
        md = """
# Title

A paragraph with **bold** text.

- item one
- item two

1. first
2. second

> A quoted line
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div>"
            "<h1>Title</h1>"
            "<p>A paragraph with <b>bold</b> text.</p>"
            "<ul><li>item one</li><li>item two</li></ul>"
            "<ol><li>first</li><li>second</li></ol>"
            "<blockquote>A quoted line</blockquote>"
            "</div>",
        )

    def test_multiline_paragraph_with_inline_elements(self):
        md = """
This is a paragraph with `code` and _italic_
and **bold** that spans multiple lines
within a single block.
"""
        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><p>This is a paragraph with <code>code</code> and <i>italic</i> "
            "and <b>bold</b> that spans multiple lines "
            "within a single block.</p></div>",
        )
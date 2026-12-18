import re
from src.mdinlineconversion import text_to_textnodes
from src.htmlnode import HTMLNode
from src.parentnode import ParentNode
from src.leafnode import LeafNode
from src.textnode import text_node_to_html_node
from src.mdblockconversion import markdown_to_blocks, block_to_block_type, BlockType

def markdown_to_html_node(markdown: str) -> ParentNode:
    blocks = markdown_to_blocks(markdown)
    raw_nodes: list[HTMLNode] = []
    for block in blocks:
        block_type = block_to_block_type(block)
        match block_type:
            case BlockType.PARAGRAPH:
                raw_nodes.append(paragraph_to_htmlnode(block))
            case BlockType.CODE:
                raw_nodes.append(codeblock_to_htmlnode(block))
            case BlockType.UNORDLIST:
                raw_nodes.append(unordered_to_htmlnode(block))
            case BlockType.ORDLIST:
                raw_nodes.append(ordered_to_htmlnode(block))
            case BlockType.QUOTE:
                raw_nodes.append(quote_to_htmlnode(block))
            case BlockType.HEADING:
                raw_nodes.append(heading_to_htmlnode(block))
            case _:
                raise ValueError(f"Unsupported Markdown Formatting: \n {block}")
    html_parent: ParentNode = ParentNode("div", raw_nodes)
    return html_parent

def text_to_children(text: str) -> list[HTMLNode]:
    children: list[LeafNode] = []
    nodes = text_to_textnodes(text)
    for node in nodes:
        children.append(text_node_to_html_node(node))
    return children

def paragraph_to_htmlnode(block: str) -> HTMLNode:
    block = block.replace("\n", " ")
    parent = ParentNode("p",text_to_children(block.strip()))
    return parent

def codeblock_to_htmlnode(block: str) -> HTMLNode:
    all_lines = block.split("\n")
    all_lines = [line.strip() for line in all_lines]
    plain_text = "\n".join(all_lines[1:-1])
    plain_text += "\n"
    text_code = LeafNode("code", plain_text)
    parent = ParentNode("pre", [text_code])
    return parent

def unordered_to_htmlnode(block: str) -> ParentNode:
    list_children: list[ParentNode] = []
    for line in block.split("\n"):
        line = line.removeprefix("- ")
        line_tag: ParentNode = ParentNode("li", text_to_children(line))
        list_children.append(line_tag)
    list_parent: ParentNode = ParentNode("ul", list_children)
    return list_parent

def ordered_to_htmlnode(block: str) -> ParentNode:
    list_children: list[ParentNode] = []
    current_line = 1
    for line in block.split("\n"):
        line = line.removeprefix(f"{current_line}. ")
        line_tag: ParentNode = ParentNode("li", text_to_children(line))
        list_children.append(line_tag)
        current_line += 1
    list_parent: ParentNode = ParentNode("ol", list_children)
    return list_parent

def quote_to_htmlnode(block: str) -> ParentNode:
    cleared_prefixes: list[str] = []
    for line in block.split("\n"):
            cleared_prefixes.append(line.removeprefix(">").strip())
    cleared_new_lines = " ".join(cleared_prefixes)
    parent = ParentNode("blockquote", text_to_children(cleared_new_lines))
    return parent
            
def heading_to_htmlnode(block: str) -> ParentNode:
    heading_number = len(re.match(r"#*", block).group(0))
    heading_text = re.match(r"#* (.*)", block).group(1)
    parent = ParentNode(f"h{heading_number}", text_to_children(heading_text))
    
    return parent
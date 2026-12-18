from enum import Enum
import re

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDLIST = "un-ordered list"
    ORDLIST = "ordered list"

def block_to_block_type(block: str) -> BlockType:
    if re.match(r"(?<!.)#{1,6} .*", block):
        return BlockType.HEADING
    if len(block.split("\n")) >= 2 and re.match(r"(?<!.)```[\s\S]*```(?!.)", block):
        return BlockType.CODE
    is_quote = True
    is_ordered = True
    ordered_number = 1
    is_unordered = True
    for line in block.split("\n"):
        if not re.match(r"(?<!.)>.*", line):
            is_quote = False
        if not re.match(r"(?<!.)- .*", line):
            is_unordered = False
        ordered_pattern = r"(?<!.)" + str(ordered_number) + r"\. .*"
        if not re.match(ordered_pattern, line):
            is_ordered = False
        ordered_number += 1
    if is_quote:
        return BlockType.QUOTE
    if is_ordered:
        return BlockType.ORDLIST
    if is_unordered:
        return BlockType.UNORDLIST
    return BlockType.PARAGRAPH

def markdown_to_blocks(markdown: str) -> list[str]:
    raw_blocks: list[str] = markdown.split("\n\n")
    blocks: list[str] = []
    for block in raw_blocks:

        block = block.strip("\n")
        block = block.strip()
        if block == "":
            continue
        blocks.append(block)
    return blocks

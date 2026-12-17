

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

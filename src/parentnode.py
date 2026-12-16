from src.htmlnode import HTMLNode

class ParentNode(HTMLNode):

    def __init__(self, tag: str,  children: list[HTMLNode], 
                 props: dict[str, str] | None = None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if not self.tag:
            raise ValueError("Missing Tag Value")
        if not self.children:
            raise ValueError("Missing Children Value")
        parent_structure: str = f"<{self.tag}>"
        for child in self.children:
            parent_structure += child.to_html()
        return f"{parent_structure}</{self.tag}>"
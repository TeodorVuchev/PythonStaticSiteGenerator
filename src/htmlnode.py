

class HTMLNode():

    def __init__(self, tag: str | None = None, value: str | None = None,
                 children: list[HTMLNode] | None = None,
                 props: dict[str,str] | None = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        html_props: str = ""
        if not self.props:
            return html_props
        for prop in self.props:
            html_props += f' {prop}="{self.props[prop]}" '
        return html_props

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.tag}, {self.value}, {self.children}, {self.props})"
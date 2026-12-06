class HTMLNode:
    def __init__(self, tag: str | None = None,
                       value: str | None = None,
                       children: list["HTMLNode"] | None = None,
                       props: dict[str, str] | None = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("to_html method not implemented")

    def props_to_html(self):
        props_str = ""
        if not self.props:
            return props_str
        for key in self.props:
            props_str += f' {key}="{self.props[key]}"'
        return props_str

    def __repr__(self):
        return f"HTMLNode(tag: {self.tag}, value: {self.value}, children: {self.children}, props: {self.props})"
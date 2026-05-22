from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def __eq__(self, other):
        return (
            self.tag == other.tag
            and len(self.children) == len(other.children)
            and all(child == other.children[i] for i, child in enumerate(self.children))
            and self.props_to_html() == other.props_to_html()
        )

    def to_html(self):
        if self.tag is None or self.tag == "":
            raise ValueError("tag cannot be empty on parent node")

        if self.children is None:
            raise ValueError("children cannot be None on a parent node")

        html = f'<{self.tag}{self.props_to_html()}>'
        for child in self.children:
            html += child.to_html()

        html += f'</{self.tag}>'
        return html
        

    def __repr__(self):
        return f"ParentNode({self.tag}, {self.children}, {self.props})"

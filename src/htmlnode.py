class HTMLNode():
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.chilren = children
        self.props = props

    def to_html(self):
        raise NotImplementedError('not implemented')

    def props_to_html(self):
        if self.props is None or len(self.props) == 0:
            return ""

        attr_str = ""
        for attr in self.props.keys():
            attr_str += f'{attr}="{self.props[attr]}" '

        return attr_str[:-1]

    def __repr__(self):
        print({
            "tag": self.tag,
            "value": self.value,
            "children": self.children,
            "props": self.props
        })


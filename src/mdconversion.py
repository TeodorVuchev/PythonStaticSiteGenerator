from src.textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, 
                          text_type: TextType) -> list[TextNode]:
    split_nodes: list[TextNode] = []
    for node in old_nodes:
        
        if node.text_type is not TextType.TEXT:
            split_nodes.append(node)
            continue
        split = node.text.split(delimiter)
        if len(split) % 2 == 0:
            raise Exception("Invalid Markdown Syntax found!")
        for i in range(len(split)):
            if split[i] == "": continue
            if i % 2 == 0:
                split_nodes.append(TextNode(split[i],TextType.TEXT))
            else:
                split_nodes.append(TextNode(split[i],text_type))
    return split_nodes
            

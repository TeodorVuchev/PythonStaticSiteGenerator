from src.textnode import TextNode, TextType
import re

#Converts raw markdown text into appropriate textnodes
def text_to_textnodes(text: str) -> list[TextNode]:
    converted_nodes: list[TextNode] = []
    converted_nodes.append(TextNode(text, TextType.TEXT))
    converted_nodes = split_nodes_link(converted_nodes)
    converted_nodes = split_nodes_image(converted_nodes)
    converted_nodes = split_nodes_delimiter(converted_nodes, "`", TextType.CODE)
    converted_nodes = split_nodes_delimiter(converted_nodes, "**", TextType.BOLD)
    converted_nodes = split_nodes_delimiter(converted_nodes, "_", TextType.ITALIC)
    return converted_nodes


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
            
def extract_markdown_images(text: str) -> list[tuple[str,str]]:
    found_images = re.findall(r"!\[(.*?)\]\((.*?)\)", text)
    return found_images

def extract_markdown_links(text: str) -> list[tuple[str,str]]:
    found_links = re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)
    return found_links

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    split_nodes: list[TextNode] = []
    for node in old_nodes:
        
        if node.text_type != TextType.TEXT:
            split_nodes.append(node)
            continue
        split_by_images = re.split(r"(!\[.*?\]\(.*?\))", node.text)
        if len(split_by_images) == 1:
            split_nodes.append(node)
            continue
        for section in split_by_images:
            if section == "": continue
            found_image = extract_markdown_images(section)
            if found_image:
                for image in found_image:
                    split_nodes.append(TextNode(image[0],TextType.IMAGE,image[1]))
            else:
                split_nodes.append(TextNode(section,TextType.TEXT))
    return split_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:

    split_nodes: list[TextNode] = []
    for node in old_nodes:
        
        if node.text_type != TextType.TEXT:
            split_nodes.append(node)
            continue
        split_by_links = re.split(r"((?<!!)\[.*?\]\(.*?\))", node.text)
        if len(split_by_links) == 1:
            split_nodes.append(node)
            continue
        for section in split_by_links:
            if section == "": continue
            found_link = extract_markdown_links(section)
            if found_link:
                for link in found_link:
                    split_nodes.append(TextNode(link[0],TextType.LINK,link[1]))
            else:
                split_nodes.append(TextNode(section,TextType.TEXT))
    return split_nodes
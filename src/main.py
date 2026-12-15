from textnode import TextNode,TextType

def main():
    testnode: TextNode = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
    print(testnode)

if __name__ == "__main__":
    main()
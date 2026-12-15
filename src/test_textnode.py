import unittest
from textnode import TextType, TextNode

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_noteq(self):
        node = TextNode("Thi is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)
    
    def test_noteq1(self):
        node = TextNode("This is a text node", TextType.BOLD, "passing")
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)
        
    def test_eq1(self):
        node = TextNode("This is a text node", TextType.BOLD, "passing")
        node2 = TextNode("This is a text node", TextType.BOLD, "passing")
        self.assertEqual(node, node2)
    

if __name__ == "__main__":
    unittest.main()
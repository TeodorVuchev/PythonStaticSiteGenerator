import unittest
from src.htmlnode import HTMLNode

class TestTextNode(unittest.TestCase):
    def test_1(self):
        node1 = HTMLNode(props={"href":"random.url", "bas":"randwwm.url"})
        node2 = HTMLNode(props={"href":"ran=dom.url"})
        node1_text = node1.props_to_html()
        node2_text = node2.props_to_html()
        self.assertNotEqual(node1_text, node2_text)

    def test_2(self):
        node1 = HTMLNode(props={"href":"random.url"})
        node2 = HTMLNode(props={"href":"random.url"})
        node1_text = node1.props_to_html()
        node2_text = node2.props_to_html()
        self.assertEqual(node1_text, node2_text)

    def test_3(self):
        node1 = HTMLNode(props={"href":"random.url", "bas":"randwwm.url"})
        node2 = HTMLNode(props={"href":"random.url", "bas":"randwwm.url"})
        node1_text = node1.props_to_html()
        node2_text = node2.props_to_html()
        self.assertEqual(node1_text, node2_text)
if __name__ == "__main__":
    unittest.main()
"""
XML Tree Adapter - Adapts XML elements to TreeNode interface.

This adapter converts XML element structures (XMLElement from xml_editor)
into the unified TreeNode interface, enabling them to be displayed
using the TreeView renderer.

Adapter Pattern: Adaptee = XMLElement, Target = TreeNode
"""

from typing import List, TYPE_CHECKING
from .tree_node import TreeNode

# Avoid circular import
if TYPE_CHECKING:
    from ..editor.xml_editor import XMLElement


class XMLTreeNode(TreeNode):
    """
    Adapter that converts XML element to TreeNode interface.
    
    This class wraps XMLElement and adapts it to the TreeNode interface,
    allowing XML structures to be displayed using the unified TreeView renderer.
    
    Example:
        root = XMLTreeNode(xml_editor.root)
        tree_string = TreeView.render(root)
    """
    
    def __init__(self, element: 'XMLElement'):
        """
        Initialize XML tree node.
        
        Args:
            element: XMLElement instance from xml_editor
        """
        self.element = element
    
    def get_label(self) -> str:
        """
        Get display label (tag with attributes).
        
        Format: <tag> [id="value", attr="value", ...]
        
        Returns:
            Formatted element label with tag and attributes
        """
        # Format attributes for display
        attrs = ', '.join(f'{k}="{v}"' for k, v in self.element.attributes.items())
        return f"{self.element.tag} [{attrs}]"
    
    def get_children(self) -> List[TreeNode]:
        """
        Get child nodes (text content + child elements).
        
        Returns XMLTextNode for text content (if exists) followed by
        XMLTreeNode for each child element.
        
        Returns:
            List of TreeNode objects (text + child elements)
        """
        children = []
        
        # Text content as special child node (if exists)
        if self.element.text:
            children.append(XMLTextNode(self.element.text))
        
        # Child XML elements
        for child_element in self.element.children:
            children.append(XMLTreeNode(child_element))
        
        return children


class XMLTextNode(TreeNode):
    """
    Special tree node for XML text content.
    
    This node represents the text content of an XML element,
    displayed as a quoted string in the tree.
    """
    
    def __init__(self, text: str):
        """
        Initialize text node.
        
        Args:
            text: Text content to display
        """
        self.text = text
    
    def get_label(self) -> str:
        """
        Get display label (quoted text).
        
        Returns:
            Text content wrapped in quotes
        """
        return f'"{self.text}"'
    
    def get_children(self) -> List[TreeNode]:
        """
        Get child nodes (always empty for text nodes).
        
        Returns:
            Empty list (text nodes are leaf nodes)
        """
        return []

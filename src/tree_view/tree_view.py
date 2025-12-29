"""
TreeView Renderer - Unified tree structure rendering.

This module provides the unified rendering logic for tree structures,
eliminating code duplication between different tree displays.

Inspired by VS Code's TreeView rendering mechanism.
"""

from typing import List
from .tree_node import TreeNode


class TreeView:
    """
    Unified tree structure renderer.
    
    This class is responsible for rendering any TreeNode-compliant structure
    into a formatted tree string with proper tree characters (├──, └──, │).
    
    This design separates rendering logic from data structure logic,
    following the Single Responsibility Principle.
    """
    
    @staticmethod
    def render(root: TreeNode) -> str:
        """
        Render a complete tree starting from root node.
        
        Args:
            root: The root TreeNode to render
            
        Returns:
            Formatted tree structure as string
        """
        lines = [root.get_label()]
        children = root.get_children()
        
        for i, child in enumerate(children):
            is_last = (i == len(children) - 1)
            lines.extend(TreeView._render_node(child, "", is_last))
        
        return '\n'.join(lines)
    
    @staticmethod
    def _render_node(node: TreeNode, prefix: str, is_last: bool) -> List[str]:
        """
        Recursively render a node and its children.
        
        Args:
            node: TreeNode to render
            prefix: Current indentation prefix
            is_last: Whether this is the last child in its parent
            
        Returns:
            List of formatted lines
        """
        lines = []
        
        # Render current node with appropriate connector
        connector = "└── " if is_last else "├── "
        lines.append(f"{prefix}{connector}{node.get_label()}")
        
        # Calculate prefix for children
        child_prefix = prefix + ("    " if is_last else "│   ")
        
        # Recursively render children
        children = node.get_children()
        for i, child in enumerate(children):
            is_last_child = (i == len(children) - 1)
            lines.extend(TreeView._render_node(child, child_prefix, is_last_child))
        
        return lines

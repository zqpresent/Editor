"""
Tree View Module - Adapter Pattern Implementation
Provides unified tree structure display for different data sources.

This module implements the Adapter pattern inspired by VS Code's TreeView mechanism:
- TreeNode: Common interface (like VS Code's TreeItem)
- TreeView: Unified renderer (like VS Code's TreeView rendering)
- Adapters: Convert different data structures to TreeNode interface
"""

from .tree_node import TreeNode
from .tree_view import TreeView
from .file_tree_adapter import FileTreeNode
from .xml_tree_adapter import XMLTreeNode, XMLTextNode

__all__ = [
    'TreeNode',
    'TreeView',
    'FileTreeNode',
    'XMLTreeNode',
    'XMLTextNode',
]

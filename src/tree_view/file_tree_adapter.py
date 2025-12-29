"""
File System Tree Adapter - Adapts file system to TreeNode interface.

This adapter converts file system structures (directories and files)
into the unified TreeNode interface, enabling them to be displayed
using the TreeView renderer.

Adapter Pattern: Adaptee = os.path, Target = TreeNode
"""

import os
from typing import List
from .tree_node import TreeNode


class FileTreeNode(TreeNode):
    """
    Adapter that converts file system structure to TreeNode interface.
    
    This class wraps os.path operations and adapts them to the TreeNode
    interface, allowing file systems to be displayed using the unified
    TreeView renderer.
    
    Example:
        root = FileTreeNode('/path/to/directory')
        tree_string = TreeView.render(root)
    """
    
    def __init__(self, path: str):
        """
        Initialize file tree node.
        
        Args:
            path: Absolute or relative path to file or directory
        """
        self.path = path
    
    def get_label(self) -> str:
        """
        Get display label (file/directory name).
        
        Returns:
            Basename of the path (file or directory name)
        """
        basename = os.path.basename(self.path)
        # For root paths, return the full path if basename is empty
        return basename if basename else self.path
    
    def get_children(self) -> List[TreeNode]:
        """
        Get child nodes (directory contents).
        
        For files, returns empty list.
        For directories, returns FileTreeNode for each item.
        
        Returns:
            List of FileTreeNode objects for directory contents
        """
        # Files have no children
        if not os.path.isdir(self.path):
            return []
        
        try:
            # Get all items in directory (excluding hidden files)
            items = []
            for item in os.listdir(self.path):
                if not item.startswith('.'):
                    item_path = os.path.join(self.path, item)
                    items.append((item, os.path.isdir(item_path), item_path))
            
            # Sort: directories first, then files, alphabetically
            items.sort(key=lambda x: (not x[1], x[0]))
            
            # Create FileTreeNode for each item
            return [FileTreeNode(item_path) for _, _, item_path in items]
            
        except PermissionError:
            # Return empty list if no permission
            return []
        except Exception:
            # Return empty list on any error
            return []

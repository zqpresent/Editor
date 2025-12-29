"""
File management utilities.
Provides directory tree display using the Adapter pattern.

Refactored to use the unified TreeView system, eliminating code duplication
with XML tree display.
"""

import os
from ..tree_view import TreeView, FileTreeNode


class FileManager:
    """Utility class for file operations."""
    
    @staticmethod
    def display_tree(path: str = '.') -> str:
        """
        Display directory tree as a formatted string using Adapter pattern.
        
        This method has been refactored to use the unified TreeView renderer
        with FileTreeNode adapter, eliminating the previous duplicate tree
        rendering logic.
        
        Args:
            path: Directory path
            
        Returns:
            Formatted tree structure string
        """
        if not path or path == '.':
            path = os.getcwd()
        
        # Validate path
        if not os.path.exists(path):
            return f"路径不存在: {path}"
        
        if not os.path.isdir(path):
            return f"不是目录: {path}"
        
        try:
            # Use adapter pattern: FileTreeNode adapts file system to TreeNode
            root = FileTreeNode(path)
            # Use unified TreeView renderer
            return TreeView.render(root)
        except PermissionError:
            return f"权限被拒绝: {path}"
        except Exception as e:
            return f"错误: {str(e)}"


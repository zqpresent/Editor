"""
TreeNode Interface - Common abstraction for tree structures.

Inspired by VS Code's TreeItem interface, this provides a unified way
to represent hierarchical data structures.
"""

from abc import ABC, abstractmethod
from typing import List


class TreeNode(ABC):
    """
    Abstract interface for tree nodes (Adapter pattern target interface).
    
    This interface is inspired by VS Code's TreeItem concept, providing
    a common abstraction for different tree-like data structures.
    
    Similar to VS Code's TreeDataProvider pattern, any data structure
    can be adapted to this interface to enable tree visualization.
    """
    
    @abstractmethod
    def get_label(self) -> str:
        """
        Get the display label for this node.
        
        Returns:
            String to display for this node
        """
        pass
    
    @abstractmethod
    def get_children(self) -> List['TreeNode']:
        """
        Get child nodes (like VS Code's TreeDataProvider.getChildren).
        
        Returns:
            List of child TreeNode objects
        """
        pass
    
    def has_children(self) -> bool:
        """
        Check if this node has children.
        
        Returns:
            True if node has at least one child
        """
        return len(self.get_children()) > 0

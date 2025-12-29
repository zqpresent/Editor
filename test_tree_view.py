#!/usr/bin/env python3
"""
Test script for tree view functionality.
Tests both file tree and XML tree display after refactoring.
"""

import os
import sys
import tempfile

# Add src to path
src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)

# Import with proper module path
from src.tree_view import TreeView, FileTreeNode, XMLTreeNode
from src.editor.xml_editor import XMLElement

def test_file_tree():
    """Test file tree display."""
    print("=" * 60)
    print("测试 1: 文件目录树显示（使用适配器模式）")
    print("=" * 60)

    # Create a temporary directory structure
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create some test files and directories
        os.makedirs(os.path.join(tmpdir, "dir1", "subdir1"))
        os.makedirs(os.path.join(tmpdir, "dir2"))
        
        with open(os.path.join(tmpdir, "file1.txt"), "w") as f:
            f.write("test")
        with open(os.path.join(tmpdir, "dir1", "file2.txt"), "w") as f:
            f.write("test")
        with open(os.path.join(tmpdir, "dir1", "subdir1", "file3.txt"), "w") as f:
            f.write("test")
        
        # Use adapter to display tree
        root = FileTreeNode(tmpdir)
        tree_output = TreeView.render(root)
        
        print(tree_output)
        print("\n✅ 文件树显示成功！\n")
        
        return True


def test_xml_tree():
    """Test XML tree display."""
    print("=" * 60)
    print("测试 2: XML树结构显示（使用适配器模式）")
    print("=" * 60)
    
    # Create a sample XML structure
    root = XMLElement("project", "proj1", "")
    root.attributes["name"] = "MyProject"
    
    src = XMLElement("src", "src1", "")
    root.add_child(src)
    
    main = XMLElement("file", "main", "Main content")
    main.attributes["name"] = "main.py"
    src.add_child(main)
    
    utils = XMLElement("file", "utils", "Utils content")
    utils.attributes["name"] = "utils.py"
    src.add_child(utils)
    
    docs = XMLElement("docs", "docs1", "")
    root.add_child(docs)
    
    readme = XMLElement("file", "readme", "README content")
    readme.attributes["name"] = "README.md"
    docs.add_child(readme)
    
    # Use adapter to display tree
    xml_root = XMLTreeNode(root)
    tree_output = TreeView.render(xml_root)
    
    print(tree_output)
    print("\n✅ XML树显示成功！\n")
    
    return True


def test_src_directory():
    """Test displaying the actual src directory."""
    print("=" * 60)
    print("测试 3: 显示实际的 src 目录")
    print("=" * 60)
    
    src_path = os.path.join(os.path.dirname(__file__), 'src')
    if os.path.exists(src_path):
        root = FileTreeNode(src_path)
        tree_output = TreeView.render(root)
        print(tree_output)
        print("\n✅ 实际目录显示成功！\n")
        return True
    else:
        print("❌ src 目录不存在\n")
        return False


def test_integration():
    """Test using FileManager and XMLEditor integration."""
    print("=" * 60)
    print("测试 4: 集成测试（通过 FileManager 和 XMLEditor）")
    print("=" * 60)
    
    from storage.file_manager import FileManager
    from editor.xml_editor import XMLEditor
    
    # Test FileManager
    print("\n--- FileManager.display_tree() ---")
    test_path = os.path.join(os.path.dirname(__file__), 'test')
    if os.path.exists(test_path):
        result = FileManager.display_tree(test_path)
        print(result)
    else:
        print("test 目录不存在")
    
    # Test XMLEditor
    print("\n--- XMLEditor.show_tree() ---")
    editor = XMLEditor("test.xml")
    
    # Create sample XML
    root = XMLElement("book", "book1", "")
    root.attributes["title"] = "Python Guide"
    
    chapter1 = XMLElement("chapter", "ch1", "Introduction to Python")
    chapter1.attributes["number"] = "1"
    root.add_child(chapter1)
    
    chapter2 = XMLElement("chapter", "ch2", "Advanced Topics")
    chapter2.attributes["number"] = "2"
    root.add_child(chapter2)
    
    section1 = XMLElement("section", "sec1", "Functions")
    chapter2.add_child(section1)
    
    editor.root = root
    editor.id_map = {
        'book1': root,
        'ch1': chapter1,
        'ch2': chapter2,
        'sec1': section1
    }
    
    tree_output = editor.show_tree()
    print(tree_output)
    
    print("\n✅ 集成测试成功！\n")
    return True


def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("树形结构显示 - 适配器模式重构测试")
    print("=" * 60 + "\n")
    
    tests = [
        test_file_tree,
        test_xml_tree,
        test_src_directory,
        test_integration,
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"❌ 测试失败: {str(e)}\n")
            import traceback
            traceback.print_exc()
            results.append(False)
    
    print("\n" + "=" * 60)
    print("测试总结")
    print("=" * 60)
    print(f"通过: {sum(results)}/{len(results)}")
    
    if all(results):
        print("\n✅ 所有测试通过！适配器模式重构成功！")
    else:
        print("\n⚠️  部分测试失败，请检查错误信息")
    
    return all(results)


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)

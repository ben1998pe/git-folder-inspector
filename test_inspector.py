#!/usr/bin/env python3
"""
Test script for GitFolderInspector.

This script tests the basic functionality of the GitFolderInspector class.
"""

import os
import sys
import subprocess
import tempfile
import shutil
from pathlib import Path

# Import the inspector class
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location("git_folder_inspector", "git-folder-inspector.py")
git_folder_inspector = importlib.util.module_from_spec(spec)
spec.loader.exec_module(git_folder_inspector)
GitFolderInspector = git_folder_inspector.GitFolderInspector


def create_test_repo():
    """Create a temporary Git repository for testing."""
    temp_dir = tempfile.mkdtemp()
    os.chdir(temp_dir)
    
    # Initialize Git repository
    subprocess.run(['git', 'init'], check=True)
    subprocess.run(['git', 'config', 'user.name', 'Test User'], check=True)
    subprocess.run(['git', 'config', 'user.email', 'test@example.com'], check=True)
    
    # Create test directory structure
    os.makedirs('src/components', exist_ok=True)
    os.makedirs('src/utils', exist_ok=True)
    
    # Create test files
    files = [
        ('src/components/Button.jsx', 'export default function Button() {}'),
        ('src/components/Modal.jsx', 'export default function Modal() {}'),
        ('src/utils/helpers.js', 'export function helper() {}'),
        ('src/utils/constants.js', 'export const API_URL = "test"'),
    ]
    
    for file_path, content in files:
        with open(file_path, 'w') as f:
            f.write(content)
        subprocess.run(['git', 'add', file_path], check=True)
        subprocess.run(['git', 'commit', '-m', f'Add {file_path}'], check=True)
    
    # Make some modifications
    with open('src/components/Button.jsx', 'w') as f:
        f.write('export default function Button() { return <button>Click me</button> }')
    subprocess.run(['git', 'add', 'src/components/Button.jsx'], check=True)
    subprocess.run(['git', 'commit', '-m', 'Update Button component'], check=True)
    
    with open('src/utils/helpers.js', 'w') as f:
        f.write('export function helper() { return "updated" }')
    subprocess.run(['git', 'add', 'src/utils/helpers.js'], check=True)
    subprocess.run(['git', 'commit', '-m', 'Update helpers'], check=True)
    
    return temp_dir


def test_inspector():
    """Test the GitFolderInspector functionality."""
    print("Creating test repository...")
    test_dir = create_test_repo()
    
    try:
        print(f"Test repository created at: {test_dir}")
        
        # Test 1: Inspect src/components
        print("\n" + "="*50)
        print("TEST 1: Inspecting src/components")
        print("="*50)
        
        inspector = GitFolderInspector('src/components')
        if inspector.scan_files():
            inspector.print_summary()
        else:
            print("Test 1 failed!")
            return False
        
        # Test 2: Inspect src/utils
        print("\n" + "="*50)
        print("TEST 2: Inspecting src/utils")
        print("="*50)
        
        inspector2 = GitFolderInspector('src/utils')
        if inspector2.scan_files():
            inspector2.print_summary()
        else:
            print("Test 2 failed!")
            return False
        
        # Test 3: Inspect entire src directory
        print("\n" + "="*50)
        print("TEST 3: Inspecting entire src directory")
        print("="*50)
        
        inspector3 = GitFolderInspector('src')
        if inspector3.scan_files():
            inspector3.print_summary()
        else:
            print("Test 3 failed!")
            return False
        
        print("\n" + "="*50)
        print("ALL TESTS PASSED! ✅")
        print("="*50)
        return True
        
    except Exception as e:
        print(f"Test failed with error: {e}")
        return False
    finally:
        # Cleanup
        print(f"\nCleaning up test repository: {test_dir}")
        shutil.rmtree(test_dir, ignore_errors=True)


if __name__ == "__main__":
    if test_inspector():
        print("\n🎉 All tests completed successfully!")
        sys.exit(0)
    else:
        print("\n❌ Tests failed!")
        sys.exit(1) 
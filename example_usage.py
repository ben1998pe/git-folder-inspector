#!/usr/bin/env python3
"""
Example usage of GitFolderInspector class.

This script demonstrates how to use the GitFolderInspector class
programmatically instead of through the CLI.
"""

import sys
from git_folder_inspector import GitFolderInspector


def main():
    # Example: Inspect the current directory
    folder_path = "."
    
    print(f"Analyzing folder: {folder_path}")
    print("=" * 50)
    
    # Create inspector instance
    inspector = GitFolderInspector(folder_path)
    
    # Check if it's a valid Git repository
    if not inspector.is_git_repository():
        print("Error: Not a Git repository or Git not available.")
        return
    
    # Scan files and collect statistics
    if inspector.scan_files():
        # Print summary
        inspector.print_summary()
        
        # Additional analysis
        print("\n" + "=" * 50)
        print("DETAILED ANALYSIS")
        print("=" * 50)
        
        # Show files by author
        print("\nFiles by author:")
        for author, count in inspector.author_counter.most_common():
            print(f"  {author}: {count} files")
        
        # Show files by commit count
        print("\nFiles by commit count:")
        sorted_files = sorted(
            inspector.file_stats.items(), 
            key=lambda x: x[1]['commits'], 
            reverse=True
        )
        for file_path, stats in sorted_files[:5]:  # Top 5
            print(f"  {file_path}: {stats['commits']} commits")
    else:
        print("Failed to scan files.")


if __name__ == "__main__":
    main() 
#!/usr/bin/env python3
"""
Git Folder Inspector - CLI tool to analyze files in a Git repository folder.

Usage:
    python git-folder-inspector.py <folder_path>

Example:
    python git-folder-inspector.py src/components
"""

import os
import sys
import subprocess
import argparse
from datetime import datetime
from collections import defaultdict, Counter
from pathlib import Path


class GitFolderInspector:
    def __init__(self, folder_path):
        self.folder_path = Path(folder_path).resolve()
        self.file_stats = {}
        self.author_counter = Counter()
        self.global_last_date = None
        
    def run_git_command(self, cmd_args, cwd=None):
        """Execute a git command and return the output."""
        try:
            result = subprocess.run(
                ['git'] + cmd_args,
                capture_output=True,
                text=True,
                cwd=cwd or self.folder_path.parent,
                check=True
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError as e:
            print(f"Error executing git command: {e}", file=sys.stderr)
            return None
        except FileNotFoundError:
            print("Error: git command not found. Make sure Git is installed.", file=sys.stderr)
            return None
    
    def is_git_repository(self):
        """Check if the current directory is a Git repository."""
        return self.run_git_command(['rev-parse', '--git-dir']) is not None
    
    def get_relative_path(self, file_path):
        """Get the relative path from the repository root."""
        repo_root = Path(self.run_git_command(['rev-parse', '--show-toplevel']))
        return file_path.relative_to(repo_root)
    
    def get_file_commit_count(self, file_path):
        """Get the number of commits that modified a file."""
        relative_path = self.get_relative_path(file_path)
        output = self.run_git_command(['log', '--oneline', '--', str(relative_path)])
        if output:
            return len(output.splitlines())
        return 0
    
    def get_last_author(self, file_path):
        """Get the last author who modified a file."""
        relative_path = self.get_relative_path(file_path)
        output = self.run_git_command([
            'log', '-1', '--format=%an', '--', str(relative_path)
        ])
        return output if output else "Unknown"
    
    def get_last_change_date(self, file_path):
        """Get the date of the last change to a file."""
        relative_path = self.get_relative_path(file_path)
        output = self.run_git_command([
            'log', '-1', '--format=%ai', '--', str(relative_path)
        ])
        if output:
            try:
                return datetime.fromisoformat(output.replace('Z', '+00:00'))
            except ValueError:
                return None
        return None
    
    def scan_files(self):
        """Scan all files in the specified folder and collect statistics."""
        if not self.folder_path.exists():
            print(f"Error: Folder '{self.folder_path}' does not exist.", file=sys.stderr)
            return False
        
        if not self.is_git_repository():
            print("Error: Not a Git repository.", file=sys.stderr)
            return False
        
        print(f"Scanning files in: {self.folder_path}")
        print("-" * 60)
        
        for file_path in self.folder_path.rglob('*'):
            if file_path.is_file():
                # Skip .git directory
                if '.git' in file_path.parts:
                    continue
                
                try:
                    commit_count = self.get_file_commit_count(file_path)
                    last_author = self.get_last_author(file_path)
                    last_date = self.get_last_change_date(file_path)
                    
                    if commit_count > 0:  # Only include files that have been committed
                        relative_path = file_path.relative_to(self.folder_path)
                        self.file_stats[str(relative_path)] = {
                            'commits': commit_count,
                            'author': last_author,
                            'date': last_date
                        }
                        
                        # Update counters
                        self.author_counter[last_author] += 1
                        
                        if last_date:
                            if self.global_last_date is None or last_date > self.global_last_date:
                                self.global_last_date = last_date
                        
                        # Print file info
                        date_str = last_date.strftime('%Y-%m-%d %H:%M:%S') if last_date else 'Unknown'
                        print(f"{str(relative_path):<40} | {commit_count:>3} commits | {last_author:<20} | {date_str}")
                
                except Exception as e:
                    print(f"Error processing {file_path}: {e}", file=sys.stderr)
        
        return True
    
    def print_summary(self):
        """Print summary statistics."""
        if not self.file_stats:
            print("\nNo files found or no commits detected.")
            return
        
        print("\n" + "=" * 60)
        print("SUMMARY")
        print("=" * 60)
        
        # Most modified file
        if self.file_stats:
            most_modified = max(self.file_stats.items(), key=lambda x: x[1]['commits'])
            print(f"Most modified file: {most_modified[0]} ({most_modified[1]['commits']} commits)")
        
        # Most frequent author
        if self.author_counter:
            most_frequent_author = self.author_counter.most_common(1)[0]
            print(f"Most frequent author: {most_frequent_author[0]} ({most_frequent_author[1]} files)")
        
        # Global last change date
        if self.global_last_date:
            print(f"Global last change: {self.global_last_date.strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Additional statistics
        total_files = len(self.file_stats)
        total_commits = sum(stats['commits'] for stats in self.file_stats.values())
        print(f"Total files analyzed: {total_files}")
        print(f"Total commits across all files: {total_commits}")
        print(f"Unique authors: {len(self.author_counter)}")


def main():
    parser = argparse.ArgumentParser(
        description="Inspect files in a Git repository folder",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python git-folder-inspector.py src/components
  python git-folder-inspector.py .
        """
    )
    parser.add_argument(
        'folder_path',
        help='Path to the folder to inspect'
    )
    
    args = parser.parse_args()
    
    inspector = GitFolderInspector(args.folder_path)
    
    if inspector.scan_files():
        inspector.print_summary()
    else:
        sys.exit(1)


if __name__ == '__main__':
    main() 
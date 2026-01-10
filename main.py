#!/usr/bin/env python3
"""
Auto Code Commenter - Automated Python Code Generator for VS Code
This tool allows users to add custom comments and code snippets to a list,
then automatically types them randomly in VS Code at randomized intervals.

Features:
- Interactive menu to add custom comments and code snippets
- Persistent storage of custom items
- Automatic typing with random intervals (0-100 seconds)
- User-friendly configuration

Requirements:
 - pyautogui
 - time
 - random
 - string
 - json

Usage:
 python3 main.py
 Then switch to VS Code within 5 seconds to activate the automation.
"""

import time
import random
import string
import pyautogui
import json
import os
from datetime import datetime

# Configuration
DELAY_BEFORE_START = 5  # seconds to switch to VS Code
MIN_INTERVAL = 0
MAX_INTERVAL = 100  # Random interval between 0-100 seconds
COMMENT_PREFIX = "# "
CONFIG_FILE = "snippets_config.json"

# Default code snippets
DEFAULT_SNIPPETS = [
    "import os",
    "import sys",
    "import json",
    "import requests",
    "import pandas as pd",
    "import numpy as np",
    "from datetime import datetime",
    "from collections import defaultdict",
    "from itertools import combinations",
    "def hello_world():",
    " print('Hello, World!')",
    "def greet(name):",
    " return f'Hello, {name}!'",
    "def factorial(n):",
    " return 1 if n <= 1 else n * factorial(n-1)",
    "def fibonacci(n):",
    " a, b = 0, 1",
    " for _ in range(n):",
    " yield a",
    " a, b = b, a + b",
    "def is_prime(n):",
    " if n < 2:",
    " return False",
    " for i in range(2, int(n**0.5) + 1):",
    " if n % i == 0:",
    " return False",
    " return True",
    "def find_max(lst):",
    " return max(lst)",
    "def find_min(lst):",
    " return min(lst)",
    "numbers = [1, 2, 3, 4, 5]",
    "squared = [x**2 for x in numbers]",
    "filtered = [x for x in numbers if x > 2]",
    "d = {x: x**2 for x in range(5)}",
    "my_dict = {'name': 'John', 'age': 30}",
    "value = my_dict.get('name')",
    "my_set = {1, 2, 3, 4, 5}",
    "my_tuple = (1, 2, 3)",
    "string = 'Python is awesome'",
    "words = string.split()",
    "joined = ' '.join(words)",
    "upper = string.upper()",
    "lower = string.lower()",
    "found = string.find('Python')",
    "try:",
    " result = 10 / 0",
    "except ZeroDivisionError:",
    " print('Cannot divide by zero')",
]

def load_snippets():
    """Load snippets from config file or use defaults."""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                data = json.load(f)
                return data.get('comments', []) + data.get('snippets', [])
        except:
            return DEFAULT_SNIPPETS
    return DEFAULT_SNIPPETS

def save_snippets(comments, snippets):
    """Save comments and snippets to config file."""
    data = {
        'comments': comments,
        'snippets': snippets,
        'last_updated': str(datetime.now())
    }
    with open(CONFIG_FILE, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"\n✓ Configuration saved to {CONFIG_FILE}")

def display_menu():
    """Display the main menu."""
    print("\n" + "="*60)
    print("       AUTO CODE COMMENTER - MENU")
    print("="*60)
    print("1. Add a Comment")
    print("2. Add a Code Snippet")
    print("3. View All Items")
    print("4. Remove an Item")
    print("5. Start Automation")
    print("6. Exit")
    print("="*60)

def add_comment(comments):
    """Add a custom comment."""
    print("\n--- Add Comment ---")
    comment = input("Enter your comment (without # prefix): ").strip()
    if comment:
        full_comment = COMMENT_PREFIX + comment
        comments.append(full_comment)
        print(f"✓ Comment added: {full_comment}")
    else:
        print("✗ Comment cannot be empty!")
    return comments

def add_snippet(snippets):
    """Add a custom code snippet."""
    print("\n--- Add Code Snippet ---")
    snippet = input("Enter your code snippet: ").strip()
    if snippet:
        snippets.append(snippet)
        print(f"✓ Snippet added: {snippet}")
    else:
        print("✗ Snippet cannot be empty!")
    return snippets

def view_items(comments, snippets):
    """View all comments and snippets."""
    all_items = comments + snippets
    print("\n" + "="*60)
    print("COMMENTS AND SNIPPETS")
    print("="*60)
    if not all_items:
        print("No items added yet.")
    else:
        for idx, item in enumerate(all_items, 1):
            prefix = "[COMMENT]" if item.startswith("#") else "[SNIPPET]"
            print(f"{idx}. {prefix} {item}")
    print("="*60)

def remove_item(comments, snippets):
    """Remove an item from the list."""
    all_items = comments + snippets
    if not all_items:
        print("\nNo items to remove!")
        return comments, snippets
    
    view_items(comments, snippets)
    try:
        idx = int(input("\nEnter the number of item to remove: ")) - 1
        if 0 <= idx < len(all_items):
            removed = all_items.pop(idx)
            print(f"✓ Removed: {removed}")
            # Redistribute back to comments and snippets
            comments = [item for item in all_items if item.startswith("#")]
            snippets = [item for item in all_items if not item.startswith("#")]
        else:
            print("✗ Invalid index!")
    except ValueError:
        print("✗ Please enter a valid number!")
    
    return comments, snippets

def generate_random_snippet(comments, snippets) -> str:
    """Generate a random useful item (comment or snippet)."""
    all_items = comments + snippets
    if not all_items:
        return "# No items configured yet"
    return random.choice(all_items)

def type_with_random_delays(text: str) -> None:
    """Type text with random delays between characters."""
    for char in text:
        pyautogui.typewrite(char, interval=0.02)
        # Add occasional longer pauses for realism
        if random.random() < 0.05:
            time.sleep(random.uniform(0.05, 0.15))

def start_automation(comments, snippets):
    """Main automation function."""
    print(f"\nAuto Code Snippets Generator started!")
    print(f"You have {DELAY_BEFORE_START} seconds to switch to VS Code editor window...")
    print("The automation will type random comments and code snippets at intervals.\n")
    
    # Countdown
    for i in range(DELAY_BEFORE_START, 0, -1):
        print(f"Starting in {i}...", end='\r')
        time.sleep(1)
    
    print("\nAutomation activated! Generating random items...\n")
    
    try:
        iteration = 0
        while True:
            iteration += 1
            # Random wait interval
            wait_time = random.uniform(MIN_INTERVAL, MAX_INTERVAL)
            print(f"[{iteration}] Waiting {wait_time:.2f} seconds before next item...")
            time.sleep(wait_time)
            
            # Get random item
            item = generate_random_snippet(comments, snippets)
            
            # Type the item
            print(f"[{iteration}] Typing: {item}")
            type_with_random_delays(item)
            
            # Press Enter to move to next line
            pyautogui.press('enter')
            time.sleep(0.5)
            
    except KeyboardInterrupt:
        print("\n\nAutomation stopped by user.")
        print("Thanks for using Auto Code Commenter!")

def main():
    """Main menu-driven function."""
    # Load existing snippets
    comments = []
    snippets = DEFAULT_SNIPPETS.copy()
    
    # Try to load from config file
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                data = json.load(f)
                comments = data.get('comments', [])
                snippets = data.get('snippets', DEFAULT_SNIPPETS.copy())
        except:
            pass
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            comments = add_comment(comments)
            save_snippets(comments, snippets)
        elif choice == '2':
            snippets = add_snippet(snippets)
            save_snippets(comments, snippets)
        elif choice == '3':
            view_items(comments, snippets)
        elif choice == '4':
            comments, snippets = remove_item(comments, snippets)
            save_snippets(comments, snippets)
        elif choice == '5':
            confirm = input("\nStart automation? (y/n): ").strip().lower()
            if confirm == 'y':
                start_automation(comments, snippets)
        elif choice == '6':
            print("\nThank you for using Auto Code Commenter!")
            break
        else:
            print("\n✗ Invalid choice! Please enter 1-6.")

if __name__ == "__main__":
    main()

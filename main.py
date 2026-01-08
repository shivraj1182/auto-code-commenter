#!/usr/bin/env python3
"""
Auto Code Commenter - Automated Random Comment Generator for VS Code

This tool automatically types random code comments in VS Code at randomized
intervals (0-100 seconds). Perfect for pranks or creative coding sessions!

Requirements:
    - pyautogui
    - time
    - random
    - string

Usage:
    python3 main.py
    Then switch to VS Code within 5 seconds to activate the automation.
"""

import time
import random
import string
import pyautogui

# Configuration
DELAY_BEFORE_START = 5  # seconds to switch to VS Code
MIN_INTERVAL = 0
MAX_INTERVAL = 100  # Random interval between 0-100 seconds
COMMENT_PREFIX = "# "

# Sample code comments library
CODE_COMMENTS = [
    "This seems useful",
    "TODO: Fix this later",
    "Why does this work?",
    "Magic happens here",
    "I have no idea what this does",
    "This is definitely not a bug",
    "Works on my machine",
    "Abandon all hope ye who enter here",
    "Here be dragons",
    "This is a feature, not a bug",
    "Future me, I'm sorry",
    "If you're reading this, it's too late",
    "The quick brown fox jumps over the lazy dog",
    "Lorem ipsum dolor sit amet",
    "One does not simply refactor legacy code",
    "Making this up as I go",
    "It's not a bug, it's a feature",
    "This will definitely break in production",
    "Seriously, don't touch this",
    "This code is held together by duct tape and prayers",
    "At this point I'm just testing you",
    "If this is a test, I'm passing",
    "Live long and prosper",
    "May the Force be with you",
    "This is the way",
    "Do or do not, there is no try",
    "I find your lack of comments disturbing",
    "The Empire strikes back",
    "Yoda approves this commit",
    "It's dangerous to go alone, take this comment",
]

def generate_random_comment() -> str:
    """Generate a random code comment."""
    return random.choice(CODE_COMMENTS)

def generate_random_code_snippet() -> str:
    """Generate a random Python-like code snippet as a comment."""
    snippets = [
        "def foo(): pass  # Incomplete function",
        "x = random.randint(0, 100)  # The answer to everything",
        "while True: break  # Logical paradox",
        "arr = [i for i in range(100)]  # List comprehension magic",
        "if __name__ == '__main__': pass  # Entry point",
        "try: pass\nexcept: pass  # Error handling",
        "lambda x: x * 2  # Anonymous function",
        "for i in range(10): print(i)  # Loop counter",
        "import sys  # System interactions",
        "class MyClass: pass  # Empty class definition",
    ]
    return random.choice(snippets)

def type_with_random_delays(text: str) -> None:
    """Type text with random delays between characters."""
    for char in text:
        pyautogui.typewrite(char, interval=0.02)
        # Add occasional longer pauses for realism
        if random.random() < 0.1:
            time.sleep(random.uniform(0.05, 0.15))

def main():
    """Main automation function."""
    print(f"Auto Code Commenter started!")
    print(f"You have {DELAY_BEFORE_START} seconds to switch to VS Code editor window...")
    print("The automation will type random comments at intervals.\n")
    
    # Countdown
    for i in range(DELAY_BEFORE_START, 0, -1):
        print(f"Starting in {i}...", end='\r')
        time.sleep(1)
    
    print("\nAutomation activated! Generating random comments...\n")
    
    try:
        iteration = 0
        while True:
            iteration += 1
            # Random wait interval
            wait_time = random.uniform(MIN_INTERVAL, MAX_INTERVAL)
            print(f"[{iteration}] Waiting {wait_time:.2f} seconds before next comment...")
            time.sleep(wait_time)
            
            # Random choice: comment or code snippet
            if random.random() < 0.7:
                comment = generate_random_comment()
            else:
                comment = generate_random_code_snippet()
            
            # Type the comment
            print(f"[{iteration}] Typing: {comment}")
            type_with_random_delays(COMMENT_PREFIX + comment)
            
            # Press Enter to move to next line
            pyautogui.press('enter')
            time.sleep(0.5)
            
    except KeyboardInterrupt:
        print("\n\nAutomation stopped by user.")
        print("Thanks for using Auto Code Commenter!")

if __name__ == "__main__":
    main()

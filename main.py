#!/usr/bin/env python3
"""
Auto Code Commenter - Automated Useful Python Code Generator for VS Code
This tool automatically types random useful Python code snippets in VS Code at randomized
intervals (0-100 seconds). Perfect for learning or creative coding sessions!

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

# 100+ lines of useful Python code snippets
CODE_SNIPPETS = [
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
    "    print('Hello, World!')",
    "def greet(name):",
    "    return f'Hello, {name}!'",
    "def factorial(n):",
    "    return 1 if n <= 1 else n * factorial(n-1)",
    "def fibonacci(n):",
    "    a, b = 0, 1",
    "    for _ in range(n):",
    "        yield a",
    "        a, b = b, a + b",
    "def is_prime(n):",
    "    if n < 2:",
    "        return False",
    "    for i in range(2, int(n**0.5) + 1):",
    "        if n % i == 0:",
    "            return False",
    "    return True",
    "def find_max(lst):",
    "    return max(lst)",
    "def find_min(lst):",
    "    return min(lst)",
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
    "    result = 10 / 0",
    "except ZeroDivisionError:",
    "    print('Cannot divide by zero')",
    "with open('file.txt', 'r') as f:",
    "    content = f.read()",
    "with open('file.txt', 'w') as f:",
    "    f.write('Hello')",
    "class Animal:",
    "    def __init__(self, name):",
    "        self.name = name",
    "class Dog(Animal):",
    "    def bark(self):",
    "        return 'Woof!'",
    "@property",
    "def area(self):",
    "    return self.width * self.height",
    "@staticmethod",
    "def add(a, b):",
    "    return a + b",
    "lambda x: x * 2",
    "map(lambda x: x**2, [1, 2, 3])",
    "filter(lambda x: x > 5, [1, 3, 5, 7, 9])",
    "sorted(data, key=lambda x: x['age'])",
    "sum([1, 2, 3, 4, 5])",
    "all([True, True, True])",
    "any([False, False, True])",
    "enumerate(['a', 'b', 'c'])",
    "zip([1, 2, 3], ['a', 'b', 'c'])",
    "reversed([1, 2, 3, 4, 5])",
    "import datetime",
    "now = datetime.datetime.now()",
    "timestamp = now.timestamp()",
    "import math",
    "math.sqrt(16)",
    "math.pi",
    "math.ceil(4.3)",
    "math.floor(4.7)",
    "import random",
    "random.randint(1, 10)",
    "random.choice([1, 2, 3])",
    "random.shuffle([1, 2, 3])",
    "import re",
    "pattern = r'\\d+'",
    "import shutil",
    "shutil.copy('src.txt', 'dst.txt')",
    "path = os.path.join('dir', 'file.txt')",
    "os.path.exists('file.txt')",
    "os.makedirs('new_dir')",
    "os.listdir('.')",
    "import glob",
    "files = glob.glob('*.py')",
    "import zipfile",
    "with zipfile.ZipFile('archive.zip') as z:",
    "    z.extractall()",
    "def decorator(func):",
    "    def wrapper(*args, **kwargs):",
    "        return func(*args, **kwargs)",
    "    return wrapper",
    "import logging",
    "logging.info('Info message')",
    "import unittest",
    "class TestCase(unittest.TestCase):",
    "    def test_something(self):",
    "        self.assertEqual(1, 1)",
    "import argparse",
    "parser = argparse.ArgumentParser()",
    "parser.add_argument('--name')",
    "args = parser.parse_args()",
    "list(range(10))",
    "reduce(lambda x, y: x + y, [1, 2, 3])",
    "from functools import reduce",
    "# Useful snippet - always explore!",
]

def generate_random_snippet() -> str:
    """Generate a random useful Python code snippet."""
    return random.choice(CODE_SNIPPETS)

def type_with_random_delays(text: str) -> None:
    """Type text with random delays between characters."""
    for char in text:
        pyautogui.typewrite(char, interval=0.02)
        # Add occasional longer pauses for realism
        if random.random() < 0.05:
            time.sleep(random.uniform(0.05, 0.15))

def main():
    """Main automation function."""
    print(f"Auto Code Snippets Generator started!")
    print(f"You have {DELAY_BEFORE_START} seconds to switch to VS Code editor window...")
    print("The automation will type random useful Python snippets at intervals.\n")
    
    # Countdown
    for i in range(DELAY_BEFORE_START, 0, -1):
        print(f"Starting in {i}...", end='\r')
        time.sleep(1)
    
    print("\nAutomation activated! Generating random snippets...\n")
    
    try:
        iteration = 0
        while True:
            iteration += 1
            # Random wait interval
            wait_time = random.uniform(MIN_INTERVAL, MAX_INTERVAL)
            print(f"[{iteration}] Waiting {wait_time:.2f} seconds before next snippet...")
            time.sleep(wait_time)
            
            # Get random snippet
            snippet = generate_random_snippet()
            
            # Type the snippet
            print(f"[{iteration}] Typing: {snippet}")
            type_with_random_delays(snippet)
            
            # Press Enter to move to next line
            pyautogui.press('enter')
            time.sleep(0.5)
            
    except KeyboardInterrupt:
        print("\n\nAutomation stopped by user.")
        print("Thanks for using Auto Code Snippets Generator!")

if __name__ == "__main__":
    main()

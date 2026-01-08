# Auto Code Commenter

🤖 An automated Python tool that randomly writes code comments in VS Code at randomized intervals (0-100 seconds).

## Overview

Auto Code Commenter is a fun and creative automation tool designed to simulate random code commenting in VS Code. It's perfect for:
- Creative coding sessions
- Pranks on fellow developers
- Testing automation scenarios
- Learning about UI automation with Python

## Features

✨ **Random Comment Generation**: Generates funny and meaningful code comments from a built-in library

⏱️ **Randomized Timing**: Types comments at completely random intervals between 0-100 seconds

🎯 **Multiple Comment Types**: Switches between fun comments and realistic Python code snippets

⌨️ **Realistic Typing**: Simulates human-like typing speed with character delays

🎨 **Highly Customizable**: Easy to configure timing, comments, and VS Code integration

## Installation

### Prerequisites
- Python 3.6+
- VS Code
- pyautogui library

### Steps

1. Clone the repository:
```bash
git clone https://github.com/shivraj1182/auto-code-commenter.git
cd auto-code-commenter
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Open VS Code and create a new Python file (or any text file)
2. Run the script:
```bash
python3 main.py
```

3. You have 5 seconds to switch to your VS Code editor window
4. The automation will start typing random comments automatically
5. Press `Ctrl+C` to stop the automation

## Configuration

Edit `main.py` to customize:

```python
DELAY_BEFORE_START = 5      # Seconds to switch to VS Code
MIN_INTERVAL = 0            # Minimum wait time (seconds)
MAX_INTERVAL = 100          # Maximum wait time (seconds)
COMMENT_PREFIX = "# "       # Comment prefix
```

## Comment Library

The tool includes 30+ pre-built comments and code snippets:
- Humorous comments like "Works on my machine"
- Realistic comments like "TODO: Fix this later"
- Code snippets like function definitions and comprehensions
- Pop culture references and movie quotes

## How It Works

1. **Initialization**: Waits for you to switch to VS Code
2. **Random Timing**: Calculates a random wait time between MIN and MAX intervals
3. **Comment Selection**: Randomly chooses between a funny comment or code snippet (70% comments, 30% snippets)
4. **Typing Simulation**: Types the comment character-by-character with realistic delays
5. **Repeat**: Continues until interrupted

## Requirements

- **pyautogui** (>=0.9.53): For simulating keyboard input
- **Python 3.6+**: For modern Python features

## Dependencies

All dependencies are listed in `requirements.txt`:
```
pyautogui>=0.9.53
```

## Safety & Warnings

⚠️ **Important**: 
- This tool has direct keyboard input capabilities. Use responsibly!
- Always ensure you're ready to interrupt it with Ctrl+C
- Don't use in production environments
- Be careful with important files

## Project Structure

```
auto-code-commenter/
├── main.py              # Main automation script
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Customization

### Adding More Comments

Edit the `CODE_COMMENTS` list in `main.py`:
```python
CODE_COMMENTS = [
    "Your custom comment here",
    "Another comment",
    # ... more comments
]
```

### Adding Code Snippets

Edit the `generate_random_code_snippet()` function:
```python
snippets = [
    "Your code snippet here",
    # ... more snippets
]
```

## License

MIT License - Feel free to use, modify, and distribute!

## Contributing

Contributions are welcome! Feel free to:
- Add more comments and code snippets
- Improve the typing simulation
- Add new features
- Report bugs

## Author

Created by [Shivraj Suman](https://github.com/shivraj1182)

## Disclaimer

This tool is provided for educational and entertainment purposes. Use it responsibly and at your own risk. The author is not responsible for any unintended consequences of using this tool.

---

**Enjoy the chaos!** 🎉

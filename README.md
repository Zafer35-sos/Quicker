# Quicker

Quicker is an early-access terminal application for developers. It provides a small interactive shell for basic file-system commands and includes a separate Gemini-powered AI chat window.

This project is a learning-focused experiment in building a simple developer command-line environment in Python.

## Features

- Interactive terminal-style shell
- List files in a directory with `ls`
- Change directories with `cd`
- Change the shell prompt color with `color`
- Open an AI chat window with `aichat`
- Open a new terminal window with `window`
- Exit the shell with `exit`
- Gemini chat with optional file upload support

## Built-In Commands

| Command | Description |
| --- | --- |
| `ls [path]` | Lists files and folders in the current or specified directory |
| `cd [path]` | Changes the current directory |
| `color <red|green|blue|reset>` | Changes the shell prompt color |
| `aichat [arg]` | Opens a new terminal window for Gemini chat |
| `window` | Attempts to open a new terminal window |
| `exit` | Closes the shell |

Inside the AI chat, type `exit` or `quit` to end the conversation. Type `upload` to provide a file path for Gemini to analyze.

## Requirements

- Python 3
- A Google Gemini API key
- Python packages:

  ```text
  google-genai
  colorama
  ```

Install the packages with:

```bash
pip install google-genai colorama
```

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Zafer35-sos/Quicker.git
   cd Quicker
   ```

2. In `ai.py`, replace:

   ```python
   YOUR_API_KEY_HERE
   ```

   with a Gemini API key.

   Prefer storing secrets in an environment variable rather than committing an API key to source control.

3. Start the shell:

   ```bash
   python shell.py
   ```

4. Type `help` to see the available commands.

You can also start the AI chat directly:

```bash
python ai.py
```

## Platform Notes

Several terminal-opening features are currently Windows-oriented and use `start cmd /k`. Running them on macOS or Linux may require additional implementation.

The `window` command is also early-stage and may not work consistently across platforms.

## Project Status

Quicker is an early-access work in progress. Some features are not finished yet, and commands and behavior may change as the project develops.

## About the Developer

I am an independent developer who enjoys learning and building new things. Quicker is part of my work to understand Python application structure, terminal interfaces, operating-system commands, and AI APIs.

I used AI during the development stages as guidance and as a teacher. I did not step back and let AI do the coding for me; I used it to learn, understand options, and guide my own implementation.

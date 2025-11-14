## GenAI CLI Tool

A lightweight CLI tool that queries Google's Gemini model and prints the AI-generated answer.

### Features

- Ask any question from the terminal


### Installation

##### Install dependencies:

```python
    uv add google-genai
```

Or with pip:

```
    pip install google-genai
```
#### Authentication
##### For zsh or bash
```python
    export GEMINI_API_KEY=<YOUR_API_KEY_HERE>
    source ~/.zshrc | ~/.bashrc
```
##### For Windows
- Search for "Environment Variables" in the search bar.
- Choose to modify System Settings. You may have to confirm you want to do this.
- In the system settings dialog, click the button labeled Environment Variables.
- Under either User variables (for the current user) or System variables (applies to all users who use the machine), click New...
- Specify the variable name as GEMINI_API_KEY. Specify your Gemini API Key as the variable value.
- Click OK to apply the changes.
- Open a new terminal session (cmd or Powershell) to get the new variable.

### Usage
```
    python cli.py "Explain quantum entanglement"
```
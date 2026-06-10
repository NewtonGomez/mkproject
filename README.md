# mkproject 

An automated, JSON-driven Command Line Interface (CLI) tool to instantly bootstrap Python projects, initialize Git repositories, and sync with GitHub.

Whether you are building a data science pipeline, a Python library, or a web scraper, `mkproject` generates the standardized folder structure and base files you need to start coding immediately.

## Features

* **JSON-Driven Templates:** Easily add or modify project archetypes without touching the Python code.
* **GitHub Integration:** Automatically creates remote repositories (public or private) using the GitHub API and pushes the initial commit.
* **Local Mode:** Bypass GitHub entirely for local-only experiments.
* **VS Code Ready:** Opens your newly created project in Visual Studio Code automatically upon completion.
* **Professional Logging:** Color-coded, timestamped terminal outputs for clean execution tracking.
* **Modern Python Packaging:** Built with `pyproject.toml` for seamless global installation.

## Installation

### Prerequisites
* Python 3.7+
* `git` installed and configured.
* A GitHub Personal Access Token (for remote repo creation).

### 1. Install the CLI
Because `mkproject` is built as a modern Python package, you can install it globally using `pip`. 

Clone the repository and install it (using the `-e` flag if you want to modify the templates or code later without reinstalling):

```bash
git clone [https://github.com/your-username/mkproject.git](https://github.com/your-username/mkproject.git)
cd mkproject
pip install -e .

```

*This automatically registers the `mkproject` command in your terminal's PATH.*

### 2. Set up your GitHub Token

To allow the tool to create repositories on your behalf, generate a Fine-Grained Personal Access Token on GitHub with `Read and Write` permissions for **Administration** and **Contents**.

Add it to your shell configuration file (`~/.bashrc`, `~/.zshrc`, etc.):

```bash
export GITHUB_TOKEN="your_personal_access_token_here"

```

## Usage

Run `mkproject --help` to see all available commands and dynamically loaded project types.

### Basic Syntax

```bash
mkproject -t <type> -n <"Project Name"> [options]

```

### Examples

**Create a Data Science project in the current directory and open VS Code:**

```bash
mkproject -t sci -n "Neural Network Benchmark" -c

```

**Create a Python library with a private GitHub repository in a specific folder:**

```bash
mkproject -t lib -n "my_utils" -p ~/Documents/Projects --private

```

**Create a throwaway Web Scraping project without touching GitHub:**

```bash
mkproject -t scrap -n "amazon_scraper" --local

```

## Adding Custom Templates

You can easily define your own architectures (like FastAPI backends or IoT scripts) by modifying the `project_templates.json` file. The CLI will automatically detect new keys and add them as valid options for the `-t` argument.

## License

This project is licensed under the **GNU General Public License v3.0 (GPLv3)** - see the [LICENSE](https://www.google.com/search?q=LICENSE) file for details.
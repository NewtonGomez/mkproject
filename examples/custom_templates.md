# Adding Custom Templates

The core philosophy of `mkproject` is flexibility. Instead of hardcoding project structures into the Python script, everything is read dynamically from `project_templates.json`.

If you frequently build APIs, Discord bots, or specialized data pipelines, you can add your own archetypes in seconds.

## Example: Adding a FastAPI Template

To add a new project type for a REST API using FastAPI, open the `project_templates.json` file and append a new key-value pair to the main object.

### The JSON Configuration

```json
{
  "api": {
    "dirs": ["app/api", "app/core", "app/models", "app/services", "tests"],
    "files": {
      "README.md": "# {name}\n\nFastAPI backend service.\n",
      ".gitignore": "__pycache__/\n*.py[cod]\nvenv/\n.env\n",
      "requirements.txt": "fastapi\nuvicorn\npydantic\n",
      "app/main.py": "from fastapi import FastAPI\n\napp = FastAPI()\n\n@app.get('/')\ndef read_root():\n    return {'message': 'Welcome to {name}'}\n"
    }
  }
}

```

### How it works

1. **The Key (`"api"`):** This becomes the argument you pass to the CLI (e.g., `mkproject -t api -n "my_service"`).
2. **`dirs` Array:** A list of relative paths. The script will automatically create nested directories using `mkdir -p`.
3. **`files` Object:** The keys are the relative file paths, and the values are the exact string content of those files.
4. **The `{name}` Variable:** Anywhere you place `{name}` inside the files or directory paths, the script will automatically replace it with the normalized *snake_case* name of the project provided by the user.

### Usage

Once saved, the CLI immediately recognizes the new type without needing to restart or recompile anything:

```bash
mkproject -t api -n "Inventory Service" -c

```

This will instantly generate:

```text
inventory_service/
├── app/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── services/
│   └── main.py
├── tests/
├── .gitignore
├── README.md
└── requirements.txt

```
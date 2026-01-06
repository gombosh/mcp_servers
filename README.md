# MCP Servers

This repository contains a collection of Python MCP servers built with the `fastmcp` library.

## Setup

This project uses `uv` for package management.

1.  **Install `uv`**:
    Follow the instructions on the official `uv` [website](https://github.com/astral-sh/uv) to install it.

2.  **Create the virtual environment**:
    ```bash
    uv venv
    ```

3.  **Install dependencies**:
    ```bash
    uv pip install -e .[dev]
    ```

## Running the server

To run the main server, execute:

```bash
uv run python main.py
```

## Running tests

To run the tests, execute:

```bash
uv run pytest
```

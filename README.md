# untitled-app

A professional, modular Python CLI application built with **Typer**, **Rich**, and packaged elegantly with **uv**.

## Features

- **Typer CLI Framework**: Command routing, callbacks, argument validation, and context support.
- **Rich Terminal UI**: Panels, color styling, and interactive layouts.
- **Robust Logger Setup**: Structured logs toggled by options like `--verbose`.
- **Modular Packaging**: Fully compliant with `pyproject.toml` standards, using `uv` as the fast compiler, build system, and virtual environment manager.
- **Unit Testing Suite**: Integrated test suite powered by `pytest`.

---

## Installation & Setup

Ensure you have [uv](https://github.com/astral-sh/uv) installed on your macOS machine:

```bash
# If you don't have uv installed yet
brew install uv
```

Initialize your virtual environment and install the package in editable mode:

```bash
# Set up a Python venv and install dependencies + package
uv venv
source .venv/bin/activate
uv pip install -e .
```

---

## Usage

Run the global script command or call the local binary:

```bash
# See options and commands
untitled-app --help

# Run the hello greeting command
untitled-app hello

# Run hello command with custom options
untitled-app hello "Adi Singh" --uppercase
```

---

## Testing

Execute the test suite with `pytest`:

```bash
pytest tests/
```

Developed with 🪄 by **Ara** ([ara.so](https://ara.so))

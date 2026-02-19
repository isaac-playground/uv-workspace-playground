# GitHub Copilot Instructions

## Project Overview

This is a **uv workspace** monorepo for the `profit-tools` suite, organized into two top-level groups:

- `packages/` — Reusable, installable Python libraries
- `applications/` — Runnable entry-point applications

### Workspace Members

| Path | Name | Type |
|------|------|------|
| `packages/profit-tools-model` | `profit-tools-model` | Library package |
| `packages/profit-tools-core-api` | `profit-tools-core-api` | Library package |
| `applications/profit-tools-web-services` | `profit-tools-web-services` | Application |
| `applications/profit-tools-web-extensions` | `profit-tools-web-extensions` | Application |

## Tooling

- **Package manager**: [`uv`](https://docs.astral.sh/uv/) — use `uv` for all dependency management, environment, and script operations. Do **not** use `pip`, `pip-tools`, or `poetry`.
- **Python version**: 3.11
- **Build backend**: `hatchling` — all workspace members (packages and applications) produce a wheel and use `hatchling` as the build backend.

## Project Structure Conventions

### Packages (`packages/*`)
- Use the **src layout**: source code lives under `src/<package_name>/`.
- Expose a `main()` entry point registered under `[project.scripts]` in `pyproject.toml`.

### Applications (`applications/*`)
- Use a **flat layout**: entry point is `main.py` at the package root.
- Register the entry point under `[project.scripts]` in `pyproject.toml`.

## Common Commands

```bash
# Sync all workspace dependencies
uv sync

# Run a specific workspace member's script
uv run --package profit-tools-core-api profit-tools-core-api
uv run --package profit-tools-model profit-tools-model
uv run --package profit-tools-web-services profit-tools-web-services
uv run --package profit-tools-web-extensions profit-tools-web-extensions

# Build a wheel for a specific member
uv build --package profit-tools-core-api

# Add a dependency to a specific member
uv add --package profit-tools-core-api <dependency>

# Add a workspace package as a dependency to another member
uv add --package profit-tools-web-services profit-tools-core-api
```

## Dependency Guidelines

- Declare dependencies in the relevant member's `pyproject.toml`, not the root.
- The root `pyproject.toml` only contains `[tool.uv.workspace]` — do not add project-level dependencies there.
- When an application depends on a workspace package, use a workspace reference (uv resolves these automatically within the workspace).

## Code Style

- Follow [PEP 8](https://peps.python.org/pep-0008/) and use type hints throughout.
- Prefer `pathlib.Path` over `os.path`.
- Keep `main()` functions as thin entry points; put logic in separate modules.

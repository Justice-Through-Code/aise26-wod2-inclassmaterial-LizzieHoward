# Contributing Guide

Thank you for considering contributing to this project!

## How to Contribute

### 1. Fork the Repository

- Click "Fork" at the top right of this repo to create your own copy.

### 2. Clone Your Fork

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
```

### 3. Create a Feature Branch

```bash
git checkout -b feature/my-new-feature
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run Pre-Commit Hooks

Ensure you have [pre-commit](https://pre-commit.com/) installed:

```bash
pre-commit install
pre-commit run --all-files
```

### 6. Make Your Changes

- Write clean, readable, and well-documented code.
- Add or update tests as needed.
- Do not commit secrets or sensitive data.

### 7. Run Tests and Linting

```bash
pytest
```
Run any other relevant checks (e.g., linting, security scans).

### 8. Commit and Push

```bash
git add .
git commit -m "Describe your changes"
git push origin feature/my-new-feature
```

### 9. Open a Pull Request

- Go to your fork on GitHub and open a Pull Request to the main repository.
- Fill out the provided PR template.

### 10. Respond to Feedback

- Make requested changes promptly.
- Ask for clarification if needed.

## Code Style

- Follow [PEP8](https://peps.python.org/pep-0008/) style for Python code.
- Use descriptive commit messages.

## Reporting Issues

- Use the issue tracker to report bugs or request features.
- Provide as much information as possible (steps to reproduce, expected behavior, etc.).

## Security

If you discover a security vulnerability, please report it privately to the maintainers.

---

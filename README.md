# GitHub Repo Activity Analyzer 🐙📊

A simple Python command-line tool that fetches and displays basic activity
information for a public GitHub repository using the GitHub REST API.

This project is intentionally kept small and clear to practice **modern Python
development fundamentals**, including typing, dataclasses, virtual environments,
and CLI utilities.

---

## Features

- Fetch repository data from GitHub
- Display stars, forks, open issues, and watchers

---

## Requirements

- Python 3.10 or higher
- Poetry

---

## Installation

### Install Poetry (if not already installed)

```bash
pip install poetry
poetry install
```
---

## Run the analyzer

```bash
poetry run github-analyze --repo [repo]
e.g. poetry run github-analyze --repo ye-myint-kyaw/suggestify
```
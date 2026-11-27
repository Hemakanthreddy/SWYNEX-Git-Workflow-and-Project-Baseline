# SWYNEX – Git Workflow and Project Baseline

![CI](https://github.com/Hemakanthreddy/SWYNEX-Git-Workflow-and-Project-Baseline/actions/workflows/ci.yml/badge.svg)

**Task 1** of my internship at **SWYNEX Technologies**: set up a clean Git workflow and a project baseline that any application can grow from.

## What's inside

| Item | Description |
|---|---|
| `README.md` | Project overview, setup and usage (this file) |
| `.gitignore` | Keeps caches, virtual envs, secrets and IDE files out of the repo |
| `docs/BRANCHING.md` | Branching strategy, commit conventions and release flow |
| `app/` | A small sample app — a command-line calculator |
| `tests/` | Unit tests for the app |
| `.github/workflows/ci.yml` | GitHub Actions: runs tests on every push and Pull Request |
| `CHANGELOG.md` | Version history |

## Project structure

```
SWYNEX-Git-Workflow-and-Project-Baseline/
├── .github/workflows/ci.yml
├── app/
│   ├── __init__.py
│   ├── calculator.py
│   └── main.py
├── docs/
│   └── BRANCHING.md
├── tests/
│   └── test_calculator.py
├── .gitignore
├── CHANGELOG.md
├── README.md
└── requirements.txt
```

## Getting started

Requires **Python 3.8+**. No external packages.

```bash
git clone https://github.com/Hemakanthreddy/SWYNEX-Git-Workflow-and-Project-Baseline.git
cd SWYNEX-Git-Workflow-and-Project-Baseline
```

### Run the app

```bash
# One-shot
python -m app.main 12 + 30
# 42.0

# Interactive
python -m app.main
>>> 9 / 3
3.0
>>> q
```

Supported operators: `+  -  *  /` (division by zero is handled gracefully).

### Run the tests

```bash
python -m unittest discover -s tests -v
```

## Git workflow (summary)

```
main      ●───────────────────────●  (v1.0.0)
           \                     /
develop     ●───●───────●───────●
                 \     /
feature/...       ●───●
```

- `main` – stable, released code only
- `develop` – integration branch
- `feature/*` – one branch per feature, merged into `develop` via Pull Request

Full details: [docs/BRANCHING.md](docs/BRANCHING.md)

## What I learned

- Structuring a repo so a new contributor can understand it in minutes
- Using `.gitignore` to keep the repo clean and secrets safe
- Feature-branch workflow with `main` / `develop` / `feature/*`
- Writing meaningful commits using Conventional Commits
- Automating tests with GitHub Actions CI

## Author

**Hemakanth Reddy** — [GitHub](https://github.com/Hemakanthreddy) · [LinkedIn](https://linkedin.com/in/hemakanth-reddy)

Internship task for **SWYNEX Technologies**.

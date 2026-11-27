# Branching Strategy & Git Workflow

This project follows a simplified **Git Flow** model.

## Branches

| Branch | Purpose | Who merges into it |
|---|---|---|
| `main` | Production-ready, stable code. Every commit here is releasable and tagged. | Only from `develop` (release) or `hotfix/*` |
| `develop` | Integration branch where finished features come together. | From `feature/*` via Pull Request |
| `feature/<short-name>` | One new feature or improvement, e.g. `feature/calculator-cli` | — (branched from `develop`) |
| `bugfix/<short-name>` | Non-urgent fix found during development | — (branched from `develop`) |
| `hotfix/<short-name>` | Urgent fix for something broken on `main` | — (branched from `main`, merged to `main` **and** `develop`) |

## Day-to-day workflow

```bash
# 1. Start from an up-to-date develop
git checkout develop
git pull origin develop

# 2. Create a feature branch
git checkout -b feature/my-feature

# 3. Work in small commits
git add .
git commit -m "feat: add my feature"

# 4. Push and open a Pull Request into develop
git push -u origin feature/my-feature
```

5. CI runs the tests on the Pull Request. Merge only when it is green.
6. Delete the feature branch after merging.

## Releasing

```bash
git checkout main
git merge --no-ff develop -m "release: v1.0.0"
git tag -a v1.0.0 -m "First stable release"
git push origin main --tags
```

## Commit message convention

Based on [Conventional Commits](https://www.conventionalcommits.org/):

| Prefix | Use for |
|---|---|
| `feat:` | A new feature |
| `fix:` | A bug fix |
| `docs:` | Documentation only |
| `test:` | Adding or updating tests |
| `chore:` | Tooling, config, housekeeping |
| `refactor:` | Code change with no behaviour change |
| `ci:` | CI/CD pipeline changes |

Example: `feat: add division with zero-check`

## Rules

- Never commit directly to `main`.
- Keep feature branches short-lived (merge within a few days).
- Pull/rebase from `develop` often to avoid big conflicts.
- Never commit secrets — `.env` files are git-ignored.
- Use `--no-ff` merges so each feature stays visible in history.

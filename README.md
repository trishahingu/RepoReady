# 🚀 RepoReady

![RepoReady Tests](https://github.com/trishahingu/RepoReady/actions/workflows/tests.yml/badge.svg)

**Make your repository ready for contributors.**

RepoReady is an open-source Python tool that analyzes local repositories and checks whether essential files and structures are present for open-source collaboration. It provides both a command-line interface (CLI) and an interactive Streamlit dashboard. 

## ✨ Features

- 📁 **Repository Scanner** – Checks essential project files and directories.
- 📊 **Health Score** – Calculates a repository health score out of 100.
- 🖥️ **CLI Interface** – Analyze repositories directly from your terminal.
- 🌐 **Interactive Dashboard** – Analyze repositories through a Streamlit web interface.
- 📄 **JSON Export** – Generate machine-readable analysis reports.
- 📝 **Markdown Export** – Generate readable repository reports.
- 💡 **Improvement Recommendations** – Identify missing files and suggested improvements.
- ⚡ **Version & Help** – Access CLI version and command information.

## 🛠️ Technologies

- Python
- Streamlit
- argparse
- Rich
- pytest

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/trishahingu/RepoReady.git
cd RepoReady
```

Install RepoReady with development and dashboard dependencies:

```bash
python -m pip install -e ".[dashboard,dev]"
```

## 🚀 Usage

### Command-Line Interface

Analyze the current repository:

```bash
repoready .
```

Analyze another repository:

```bash
repoready "path/to/repository"
```

Use `--quiet` to print only the numeric health score (0–100), or `--verbose`
to see each checked path and the Python test file count before the full report.
The modes are mutually exclusive. Both allow exports; quiet mode hides save
confirmations but still reports errors on stderr.

```bash
repoready . --quiet --json report.json
repoready . --verbose
```

Export a JSON report: 

```bash
repoready . --json report.json
```

Export a Markdown report:

```bash
repoready . --markdown report.md
```

Display the version:

```bash
repoready --version
```

Display help:

```bash
repoready --help
```

### 🌐 Streamlit Dashboard

Launch the interactive dashboard:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

Enter your repository's local path and click **Analyze Repository**.

### Dashboard Features

- Repository path input and scanning.
- Visual repository health score.
- Files found and missing statistics.
- Repository analysis table.
- JSON and Markdown report downloads.
- Automatic improvement recommendations.
- About and usage guide pages.

## 🔍 What Does RepoReady Check?

| Check | Purpose | Default weight |
|---|---|---:|
| README.md | Project documentation | 20 |
| LICENSE | Open-source license | 15 |
| CONTRIBUTING.md | Contribution guidelines | 10 |
| CODE_OF_CONDUCT.md | Community standards | 10 |
| .gitignore | Git ignore configuration | 5 |
| pyproject.toml | Project configuration | 15 |
| tests/ | Directory containing Python tests | 25 |

The score is 100 × satisfied weight ÷ total weight, rounded to the nearest
integer. Missing checks add to the total but earn no credit; a `tests/`
directory only earns credit if the scanner finds Python test files. An empty
result gives 0 and grade `N/A`. The reported found and missing counts are
unweighted.

The CLI and dashboard use the defaults above. When calling the Python
function, supply a mapping to override selected weights:

```python
health = calculate_health_score(scan_results, weights={"README.md": 30})
```

Weights must be positive finite numbers; absent or invalid overrides fall
back to the default (1 for an unlisted check). Only checks in `scan_results`
enter the calculation. This is a readiness indicator, not a complete
evaluation of repository quality.

## 🧪 Run Tests

Run the test suite:

```bash
python -m pytest tests/ -v
```

## 🤝 Contributing

Contributions are welcome!

1. Fork this repository.
2. Create a new branch.
3. Make your changes.
4. Run the tests.
5. Submit a pull request.

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before contributing.

## 📄 License

This project is licensed under the [MIT License](LICENSE).

## 👩‍💻 Author

**Trisha Hingu**

GitHub: [@trishahingu](https://github.com/trishahingu)

---

⭐ If you find RepoReady useful, consider giving the repository a star!!

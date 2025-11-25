# GitHub Dependency Graph Issue Replication

This project replicates the issue described in [GitHub Community Discussion #166832](https://github.com/orgs/community/discussions/166832).

## The Problem 🐛

When a Python package is published to PyPI, GitHub's dependency graph may track it incorrectly:
- **Expected:** Package tracked as `vllm` (the PyPI package name)
- **Actual:** Package tracked as `github.com/vllm-project/vllm` (the GitHub URL)

This causes the "Used by" counter to show 0 dependents, even when other projects depend on it.

## Root Cause 🔍

GitHub's dependency graph is auto-generated based on PyPI metadata. The issue occurs when:
1. PyPI package metadata doesn't properly link to the GitHub repository
2. GitHub cannot establish the connection between PyPI package name and GitHub repo
3. The dependency graph defaults to using the GitHub URL as the identifier

## Demonstration

This repo contains two example configurations:

### ❌ Broken Configuration (`broken_setup.py`)
```python
setup(
    name="my-package",
    version="0.1.0",
    # Missing or incorrect GitHub URL
    url="https://example.com",
)
```

### ✅ Fixed Configuration (`fixed_setup.py`)
```python
setup(
    name="my-package",
    version="0.1.0",
    url="https://github.com/username/repo",  # Correct GitHub URL
    project_urls={
        "Source": "https://github.com/username/repo",
        "Bug Tracker": "https://github.com/username/repo/issues",
    }
)
```

## Solution Steps 🛠️

1. **Update Package Metadata:** Ensure `setup.py` or `pyproject.toml` includes correct GitHub URL
2. **Publish New Version:** Release a new version to PyPI to refresh metadata
3. **Verify PyPI Page:** Check that PyPI shows the correct GitHub link
4. **Wait:** GitHub's dependency graph can take several days to update
5. **Note:** There is NO manual setting to configure this - it's fully automatic

## Why This Matters 📊

- Accurate dependency tracking helps users discover your project
- "Used by" counts provide social proof and project visibility
- Proper linking enables GitHub's security alerts for dependents

## Verified Real-World Status (November 2025) 🔍

### vllm-project/vllm ❌ STILL BROKEN
- **Dependency Graph:** Shows "github.com/vllm-project/vllm"
- **Dependents Found:** 0 Repositories, 0 Packages
- **Message:** "We haven't found any dependents for this repository yet"
- **PyPI Issue:** No GitHub homepage link on [PyPI page](https://pypi.org/project/vllm/)
- **Impact:** One of the most popular LLM libraries can't track its thousands of dependents

### thu-ml/tianshou ✅ WORKING
- **Dependency Graph:** Shows "tianshou" with package selector dropdown
- **Dependents Found:** 445 Repositories, 19 Packages
- **PyPI Status:** Properly links to GitHub repository
- **Result:** Users can choose between "tianshou" or "github.com/thu-ml/tianshou"

### Key Finding 💡
The issue reporter was RIGHT and the "bot" response was ACCURATE (but got dismissed 😅):
- vLLM's PyPI metadata is missing GitHub URL
- The "Used by counter" setting mentioned in GitHub docs DOES exist
- But it only appears AFTER GitHub successfully links the package
- Without proper PyPI metadata, GitHub can't establish the connection

## Status

This issue was reported in July 2024 and **remains unresolved as of November 2025**.
# community-166832

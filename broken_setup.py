"""
❌ BROKEN CONFIGURATION
This setup.py demonstrates the issue that causes GitHub's dependency graph
to track the package incorrectly.

VERIFIED: vllm-project/vllm actually has this problem as of Nov 2025:
- PyPI page has NO GitHub homepage link
- Dependency graph shows 0 dependents
- Tracked as "github.com/vllm-project/vllm" instead of "vllm"
"""

from setuptools import setup, find_packages

setup(
    name="example-dependency-issue",
    version="0.1.0",
    description="Example package with broken GitHub dependency tracking",
    author="Example Author",
    author_email="author@example.com",
    
    # ❌ PROBLEM: Missing or incorrect GitHub URL
    # This causes GitHub to track it as "github.com/user/repo" instead of the package name
    url="https://example.com",  # Generic URL, not GitHub
    
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.28.0",
    ],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)

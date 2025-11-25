"""
✅ FIXED CONFIGURATION
This setup.py demonstrates the correct way to configure GitHub dependency tracking.
"""

from setuptools import setup, find_packages

setup(
    name="example-dependency-issue",
    version="0.1.0",
    description="Example package with proper GitHub dependency tracking",
    author="Example Author",
    author_email="author@example.com",
    
    # ✅ SOLUTION: Include correct GitHub repository URL
    url="https://github.com/austenstone/community-166832",
    
    # ✅ BEST PRACTICE: Use project_urls for additional links
    project_urls={
        "Source": "https://github.com/austenstone/community-166832",
        "Bug Tracker": "https://github.com/austenstone/community-166832/issues",
        "Documentation": "https://github.com/austenstone/community-166832#readme",
    },
    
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

"""
Script to test how GitHub tracks dependencies.

This simulates a dependent project that imports our package.
When this is committed to a GitHub repo with a requirements.txt or similar,
GitHub's dependency graph should detect the dependency.
"""

# This would normally cause the dependency to be tracked
# But if the package metadata is broken, GitHub won't connect it properly
try:
    from example_package import hello
    print(hello())
except ImportError:
    print("Package not installed. Run: pip install -e .")

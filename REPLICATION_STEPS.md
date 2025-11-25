# How to Replicate the Issue 🔬

## Step 1: Create a Package with Broken Metadata

1. Use `broken_setup.py` or `pyproject_broken.toml`
2. Build the package: `python -m build`
3. Upload to PyPI: `twine upload dist/*`

## Step 2: Check PyPI Page

Visit your package on PyPI (e.g., `https://pypi.org/project/your-package/`)

**Expected Issue:** ❌
- Homepage link is missing or points to non-GitHub URL
- No "Source" or "Repository" links visible
- GitHub cannot associate this with your repo

## Step 3: Check GitHub Dependency Graph

Visit: `https://github.com/YOUR_USERNAME/YOUR_REPO/network/dependents`

**Expected Issue:** ❌
- Shows "github.com/YOUR_USERNAME/YOUR_REPO" instead of package name
- "Used by" counter shows 0 or incorrect count
- Cannot select different package names in dropdown

## Step 4: Create a Dependent Project

1. Create another GitHub repo
2. Add your package to `requirements.txt`:
   ```
   your-package>=0.1.0
   ```
3. Commit and push

## Step 5: Verify the Issue

**What Should Happen:** ✅
- Dependent repo appears in your package's "Used by" count
- Dependency is tracked under package name (e.g., "vllm")

**What Actually Happens:** ❌
- Dependent repo doesn't appear
- Dependency tracked incorrectly as GitHub URL
- No connection between PyPI package and GitHub repo

## Step 6: Apply the Fix

1. Update to `fixed_setup.py` or `pyproject_fixed.toml`
2. Increment version number
3. Rebuild and republish to PyPI
4. Verify PyPI page shows GitHub links
5. **Wait 24-72 hours** for GitHub to refresh its dependency graph

## Step 7: Verify the Fix

After waiting period:
- Check `/network/dependents` again
- Should now show correct package name
- "Used by" count should update
- Dropdown should allow selecting package name vs URL

## Notes 📝

- **No manual setting exists** to force this - it's fully automatic
- The fix requires a new PyPI release
- GitHub's update cycle is not immediate
- This affects discoverability and "Used by" metrics significantly

## Real-World Example

The original issue from vllm-project:
- **Broken:** `https://github.com/vllm-project/vllm/network/dependents` showed "github.com/vllm-project/vllm"
- **Expected:** Should show "vllm" (the PyPI package name)
- **Impact:** Thousands of actual dependents not showing up in count

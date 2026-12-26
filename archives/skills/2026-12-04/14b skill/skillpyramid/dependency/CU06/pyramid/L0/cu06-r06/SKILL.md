---
name: dependency-cu06-cu06-r06
description: |
  Provisional Skill: Glyph Installation Dependency Management
---

### Provisional Skill: Glyph Installation Dependency Management

**Supported Rules:**
- **Glyph installation** is a valid first step when `runtime_ready` is pre-supplied, as it directly satisfies the `glyph_ready` required output.
- **Sequential installation** of non-conflicting components (e.g., `font`, `screen`, `text`) is permissible if they do not depend on unmet prerequisites.
- **Installation failure** on `install_print` indicates a **missing prerequisite** not explicitly listed in the tool descriptions, likely related to uninstalled or unordered dependencies (e.g., `layout`, `raster`, or `export` components).

**Applicability:**
- The trajectory confirms that installing `glyph` alone fulfills the task goal, but additional components like `print` require untested dependencies. The failure at step 5 rules out installing `print` without resolving its prerequisites, though the exact dependencies remain unspecified.

**Unresolved Cases:**
- Alternative explanations for the `print` failure include missing components (e.g., `layout_ready`), insufficient work units, or an invalid installation order. The evidence does not confirm which specific prerequisite was unmet. 

**Observations:**
- Steps 1–4 successfully added `glyph`, `font`, `screen`, and `text` without voiding the image.
- Step 5’s `install_print` attempt triggered irreversible failure, indicating a dependency not satisfied by the current `available_outputs` (`font_ready`, `glyph_ready`, `runtime_ready`, `screen_ready`, `text_ready`). 

**Conclusion:**
Install `glyph` first when `runtime_ready` is pre-supplied. Avoid installing components with unverified prerequisites (e.g., `print`) until dependencies are explicitly confirmed.

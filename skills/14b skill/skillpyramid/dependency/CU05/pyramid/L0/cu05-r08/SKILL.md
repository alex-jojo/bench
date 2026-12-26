---
name: dependency-cu05-cu05-r08
description: |
  Provisional Skill: Layout Dependency Resolution
---

### Provisional Skill: Layout Dependency Resolution

**Supported Rules:**
- **Installation Order Sensitivity:** Installing `layout_ready` is a prerequisite for some components (e.g., `preview_ready`), but the trajectory shows that installing `layout_ready` alone does not guarantee compatibility with subsequent components like `preview_ready`. 
- **Prerequisite Validation:** Installing a component (e.g., `install_preview`) requires verifying all implicit dependencies, even if earlier steps (e.g., `layout_ready`) appear successful. The failure at step 6 indicates a missing prerequisite not explicitly documented in the tool descriptions.

**Applicability:**
- When `layout_ready` is a required output, ensure no further installations (e.g., `preview_ready`) are attempted without explicit confirmation of their prerequisites via `inspect`. The trajectory shows that installing `preview_ready` after `layout_ready` failed due to an untested dependency, which could involve unlisted prerequisites (e.g., `raster_ready` or `runtime_ready` versions).

**Unresolved Cases:**
- The exact missing prerequisite for `install_preview` is unspecified. The evidence rules out `layout_ready` as the issue (since it was already present), but alternative explanations include missing dependencies like `print_ready` or `export_ready`, which were not installed in this trajectory.

**Preserved Explanations:**
- The failure does not invalidate the prior steps (glyph, font, text, layout, raster installations). However, it highlights the need to validate all dependencies for subsequent components using `inspect` before installation.

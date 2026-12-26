---
name: dependency-cu03-cu03-r10
description: |
  Provisional Skill: PDF Installation Dependency Check
---

### Provisional Skill: PDF Installation Dependency Check

**Supported Rules:**
- **Prerequisite Dependency:** Installing `pdf_ready` requires prior installation of components that provide foundational processing capabilities (e.g., `layout_ready`, `raster_ready`, or `runtime_ready` beyond the initial stock). The failure to install `pdf_ready` in this case confirms that at least one such prerequisite was unmet.
- **Observation Consistency:** The trajectory shows that `runtime_ready` was present initially, but installing `pdf_ready` failed despite `font_ready` and `glyph_ready` being added. This rules out font/glyph as sufficient prerequisites for PDF.

**Applicability:**
- Before installing `pdf_ready`, verify that all required dependencies (e.g., `layout_ready`, `raster_ready`) are already present in `available_outputs`. If not, install them first.

**Unresolved Cases:**
- **Untested Possibility:** Could `pdf_ready` depend on a combination of components not tested here (e.g., `preview_ready` + `print_ready`)? The evidence does not confirm or rule this out.
- **Alternative Explanation:** The failure might stem from a missing resource (e.g., insufficient `work_units`), but the trajectory shows 8 `work_units` remained after the failed PDF install, which is sufficient for installation.

**Key Inference:**
The failure to install `pdf_ready` establishes that **a prerequisite component was missing**, but the specific dependency is not fully identified. Future tasks should prioritize installing known dependencies (e.g., `layout_ready`, `raster_ready`) before attempting `pdf_ready`.

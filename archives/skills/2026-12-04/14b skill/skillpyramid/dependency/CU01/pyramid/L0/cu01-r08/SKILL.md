---
name: dependency-cu01-cu01-r08
description: |
  Provisional Skill: Dependency Inference for Component Installation
---

### Provisional Skill: Dependency Inference for Component Installation

**Supported Rules:**
- **Installation Order Matters:** The trajectory shows that installing `layout_ready` required prior installation of `glyph_ready`, `font_ready`, and `text_ready`. This implies a dependency chain: `glyph` → `font` → `text` → `layout`.
- **Prerequisite Validation:** Attempting to install `preview_ready` failed due to a "missing_processing_prerequisite." This confirms that `preview` depends on unmet conditions not satisfied by the current `available_outputs` (e.g., missing `export_ready`, `pdf_ready`, or `print_ready`).

**Applicability:**
- When installing components like `layout`, ensure all prerequisite components (e.g., `glyph`, `font`, `text`) are installed first.
- Before installing `preview`, verify that its dependencies (e.g., `export`, `pdf`, or `print`) are already present in `available_outputs`.

**Unresolved Cases:**
- The exact prerequisite for `preview` is unspecified. While the failure rules out installing `preview` without it, alternative dependencies (e.g., `export`, `print`, or another untested component) remain plausible.
- No evidence confirms whether `layout` depends on `raster` (installed in step 5) or if that installation was incidental.

**Observations:**
- Steps 1–4 successfully built up to `layout_ready` by installing `glyph`, `font`, and `text` in sequence.
- Step 6’s failure with `preview` highlights that not all components can be installed independently of their prerequisites, even if they are not explicitly listed in `starting_stock`.

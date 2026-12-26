---
name: dependency-cu11-cu11-r08
description: |
  Provisional Skill: Layout Installation Prerequisites
---

### Provisional Skill: Layout Installation Prerequisites

**Supported Rules:**
- **Layout dependency chain:** Installing `layout_ready` requires prior installation of `glyph_ready`, `font_ready`, and `text_ready` (observed in steps 1–4). These components must be installed in sequence before `layout_ready` can be achieved.
- **Avoid redundant installations:** Installing components beyond the required output (e.g., `install_export` in step 6) risks voiding the image if prerequisites are unmet. The required output for this task was `layout_ready`, not `export_ready`.

**Applicability:**
- This skill applies to tasks where `layout_ready` is the sole required output. Install only `glyph`, `font`, and `text` as prerequisites. Do not install unrelated components like `export` unless explicitly required.

**Unresolved Cases:**
- The exact prerequisite for `install_export` (step 6) is untested. The failure to install it may stem from a missing dependency (e.g., `print_ready`, `preview_ready`, or another untested component). However, the evidence rules out that `layout_ready` alone satisfies `export`’s prerequisites.

**Alternative Explanations:**
- The `install_export` failure could be due to a missing component not listed in `available_outputs` (e.g., `print_ready`). However, the trajectory does not confirm this, so it remains an untested possibility.

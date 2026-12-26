---
name: dependency-cu04-cu04-r20
description: |
  Provisional Skill: Dependency-Ordered Component Installation
---

### Provisional Skill: Dependency-Ordered Component Installation

**Supported Rules:**
- **Prerequisite Validation:** Before installing a component, verify that all required prerequisites are already present in `available_outputs` (via `inspect`). Installing a component with missing prerequisites voids the image.
- **Installation Sequence:** Components like `text_ready` may depend on prior installations (e.g., `font_ready`, `glyph_ready` in this case). Install dependencies first to avoid irreversible failures.
- **Submission Timing:** Submit only when `required_output` (e.g., `text_ready`) is confirmed in `available_outputs` via inspection.

**Applicability:**
- Use `inspect` to infer missing prerequisites and validate installation order.
- Prioritize installing components with no dependencies first (e.g., `runtime_ready` was already present in this case).
- Avoid installing components with unmet prerequisites (e.g., `install_raster` failed here due to missing dependencies).

**Unresolved Cases:**
- The exact dependency graph for components (e.g., what prerequisites `raster_ready` requires) is not explicitly documented in the provided context.
- Alternative explanations for failures (e.g., resource exhaustion vs. missing prerequisites) are not ruled out by this trajectory.

**Observed Steps:**
- Successful installation of `text_ready` required prior installation of `font_ready` and `glyph_ready`.
- Attempting `install_raster` failed due to `missing_processing_prerequisite`, indicating unmet dependencies not addressed in this case.

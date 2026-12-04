---
name: dependency-cu11-cu11-r18
description: |
  Provisional Skill: Screen Installation Prerequisites
---

### Provisional Skill: Screen Installation Prerequisites

**Observed Conditions:**
- Installing `screen_ready` failed after installing `font_ready` and `glyph_ready` (with `runtime_ready` already present). The error indicated a "missing_processing_prerequisite," implying dependencies beyond the installed components.

**Supported Rules:**
- **Dependency Inference:** The `screen_ready` component requires more than just `font_ready`, `glyph_ready`, and `runtime_ready`. At least one additional prerequisite (e.g., a missing component or installation order constraint) was unmet in this case.
- **Installation Order Sensitivity:** The failure occurred despite installing `font` and `glyph`, suggesting that either (1) a different installation sequence is required, or (2) another component (e.g., `layout`, `raster`, or `text`) is a hidden dependency for `screen`.

**Untested Possibilities:**
- The missing prerequisite could be a component not yet installed (e.g., `layout_ready` or `print_ready`).
- The failure might stem from an installation order constraint (e.g., `font` must be installed *after* `glyph` or vice versa).

**Alternative Explanations:**
- The `screen` component may require a combination of `font`, `glyph`, and `runtime` *plus* a specific resource (e.g., `work_units` or `release_candidates`) that was exhausted or misconfigured.
- The error could reflect a system-level constraint (e.g., `screen` cannot be installed if `export` or `preview` is missing, though this is not explicitly stated in the tool definitions).

**Actionable Guidance:**
- Before installing `screen`, inspect available outputs to confirm all prerequisites are met. If dependencies are unclear, prioritize installing components explicitly listed as prerequisites for `screen` (if documented) or test installation order variations.

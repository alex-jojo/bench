---
name: dependency-cu07-cu07-r06
description: |
  Provisional Skill: Glyph Installation Prerequisites
---

### Provisional Skill: Glyph Installation Prerequisites

**Observed Conditions**:  
- Installing `install_glyph` directly produces `glyph_ready` without requiring prior components (as no prerequisite failure occurred during its installation).  
- Subsequent installations of `font`, `text`, and `layout` succeeded, suggesting these components are independent of `glyph_ready`.  
- Attempting `install_preview` triggered a `missing_processing_prerequisite` error, voiding the image. This implies `preview` depends on an unlisted prerequisite not satisfied by the current `available_outputs` (e.g., `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, `text_ready`).  

**Supported Rules**:  
- Install only components explicitly required for `required_output` (`glyph_ready` in this case). Unnecessary installations (e.g., `preview`) risk voiding the image due to hidden dependencies.  
- `install_glyph` does not require prerequisites based on successful execution.  

**Unresolved Cases**:  
- The exact prerequisite for `install_preview` is unspecified in tool descriptions. Alternative explanations include:  
  - A dependency on a component not installed (e.g., `print`, `raster`, or `export`).  
  - A system-level dependency (e.g., `runtime_ready` must be installed before certain tools, though it was already present).  

**Actionable Insight**:  
Avoid installing components unrelated to the target output (`glyph_ready`) to prevent unintended voids. If `preview` is required, inspect its dependencies first using `inspect` to confirm prerequisites are met.

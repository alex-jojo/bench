---
name: dependency-cu04-cu04-r16
description: |
  Provisional Skill: Raster Installation Prerequisites
---

### Provisional Skill: Raster Installation Prerequisites

**Supported Rules**  
- Installing `raster_ready` requires all prerequisite components to be present in `available_outputs` before execution.  
- The trajectory shows that installing `install_raster` failed with `"missing_processing_prerequisite"`, indicating a dependency not met despite prior installations of `glyph`, `font`, `text`, `layout`, and `screen`.  

**Applicability**  
- The failure at step 6 (installing `raster`) confirms that at least one unmet prerequisite exists for `raster_ready`.  
- The evidence rules out that prerequisites were satisfied, as the system explicitly voided the candidate.  

**Unresolved Cases**  
- The specific missing prerequisite is not identified in the observations. Possible candidates include components like `print_ready` or `export_ready` (not installed in this trajectory), or dependencies not explicitly listed in the tool descriptions.  
- Alternative explanations: The `layout_ready` or `runtime_ready` (already present) might have been insufficient, or a sequential dependency (e.g., `install_layout` must precede `install_raster`) was violated.  

**Preserved Explanations**  
- The trajectory does not confirm whether `raster` depends on uninstalled components or a specific order of installation.  
- A single example (this failure) cannot establish that `print_ready` or other components are always required for `raster_ready`.  

**Actionable Insight**  
Always inspect `available_outputs` and prerequisites before installing `raster`, as the failure here suggests a hidden dependency not covered by the installed components.

---
name: dependency-cu01-cu01-r04
description: |
  Provisional Skill: Dependency Validation Before Installation
---

### Provisional Skill: Dependency Validation Before Installation

**Supported Rules**  
- Installing a component with missing prerequisites **voids the image** and ends the order.  
- The `install_pdf` tool **requires unmet dependencies** (not explicitly listed in available_outputs at step 4).  
- Reusing existing outputs (e.g., `runtime_ready`) is valid but does not substitute for required prerequisites of new installations.  

**Applicability**  
- **Observed**: Installing `font_ready` and `text_ready` did not trigger failures, but `install_pdf` failed due to a missing prerequisite.  
- **Inferred**: The PDF component likely depends on an uninstalled or unlisted output (e.g., `layout_ready`, `raster_ready`, or another unspecified component).  

**Unresolved Cases**  
- **Untested possibility**: The PDF prerequisite might be satisfied by an uninstalled component (e.g., `layout` or `raster`).  
- **Evidence rules out**: Installing PDF without verifying its prerequisites (as done in step 4) is invalid in this context.  

**Preserved Alternatives**  
- The missing prerequisite could be a dependency not explicitly named in the tool’s description.  
- The failure might also stem from an interaction between multiple uninstalled components.  

**Actionable Insight**  
Always inspect prerequisites for target components before installation. Use `inspect` to validate available_outputs against required dependencies for any installation tool.

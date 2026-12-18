---
name: dependency-cu01-cu01-r02
description: |
  Skill: Export Installation Prerequisites
---

### Skill: Export Installation Prerequisites  
**Supported Rules**:  
- **Dependency Rule**: Installing `export_ready` requires prerequisite components (e.g., `layout_ready`, `text_ready`, or `runtime_ready`) to be installed first.  
- **Single-Use Constraint**: Installing a component that is already ready or missing prerequisites voids the image and ends the order.  

**Applicability**:  
- Applies when `export_ready` is the target output.  
- Requires checking `available_outputs` via `inspect` to confirm prerequisites are met before calling `install_export`.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisites for `export_ready` (e.g., `layout_ready` or `text_ready`) are not explicitly defined in the evidence.  
- **Evidence Rules Out**: Installing `export_ready` without `runtime_ready` (already present in starting stock) was insufficient, indicating additional dependencies.  

**Observations**:  
- The trajectory failed at `install_export` due to a "missing_processing_prerequisite" error, despite `runtime_ready` being available.  
- `glyph_ready` and `raster_ready` were installed but did not satisfy the export dependency.  

**Preserved Alternatives**:  
- The missing prerequisite could be `layout_ready`, `text_ready`, or another component not installed in the trajectory.  
- The failure could also stem from an unlisted dependency or a rule violation (e.g., incorrect installation order).  

**Action Guidance**:  
- Always inspect `available_outputs` before installing `export_ready`.  
- Ensure all potential prerequisites (e.g., `layout_ready`, `text_ready`) are installed to avoid voiding the image.

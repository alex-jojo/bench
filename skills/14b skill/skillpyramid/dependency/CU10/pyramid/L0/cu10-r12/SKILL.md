---
name: dependency-cu10-cu10-r12
description: |
  Provisional Skill: Preview Installation Dependency
---

### Provisional Skill: Preview Installation Dependency

**Supported Rule:**  
To install the `preview_ready` component, the `layout_ready` prerequisite must be installed first. The trajectory shows that installing `preview` without `layout_ready` caused a `missing_processing_prerequisite` failure, voiding the image.

**Applicability:**  
- **Established:** The evidence rules out installing `preview` without `layout_ready`.  
- **Untested:** Whether other components (e.g., `raster_ready`, `export_ready`) are also prerequisites for `preview` remains unverified.  

**Unresolved Cases:**  
- The dependency graph for `preview` is not fully specified. While `layout_ready` is confirmed as a prerequisite, the system may require additional components not tested in this instance.  

**Preserved Inputs/Operations:**  
- Reuse `runtime_ready` from `starting_stock`.  
- Install `layout_ready` before attempting `preview`.  
- Avoid redundant installations (e.g., `font`, `glyph`, `text` were installed but unrelated to the failure).  

**Goal Scope:**  
Focus on installing only the minimal required components (`layout`, `preview`) to achieve `preview_ready` without voiding the image.

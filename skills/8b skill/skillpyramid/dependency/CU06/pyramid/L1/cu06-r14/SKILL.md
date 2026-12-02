---
name: dependency-cu06-cu06-r14
description: |
  Skill: Print Installation Prerequisite Dependency with shared validation
---

### Skill: Print Installation Prerequisite Dependency  
**Supported Rules**:  
- **Install Layout before Print**: The failure to install `print_ready` (step 5) indicates a missing prerequisite. The available outputs at step 4 included `font_ready`, `glyph_ready`, `runtime_ready`, `screen_ready`, and `text_ready`, but **Layout** (`layout_ready`) was absent. This suggests `print_ready` depends on `layout_ready`, which was not installed.  
- **No Work Units Exhaustion**: The remaining work units (6) and calls (8) after step 5 imply the failure was due to a prerequisite check, not resource depletion.  

**Applicability**:  
- **Relevant**: If `layout_ready` is required for `print_ready`, installing `layout` before `print` avoids failure.  
- **Unresolved**: The evidence does not confirm whether `layout_ready` is the sole missing prerequisite or if other components (e.g., `export_ready`, `preview_ready`) are also required.  

**Unresolved Cases**:  
- **Alternative Dependencies**: The failure could stem from unobserved dependencies (e.g., `pdf_ready` or `raster_ready`).  
- **Runtime Readiness**: While `runtime_ready` was present, its role in `print_ready` is unclear (e.g., does `print` require `runtime` to be active?).  

**Observations**:  
- **Confirmed**: `print_ready` installation failed due to a prerequisite check, not resource limits.  
- **Ruled Out**: Components like `text_ready` and `runtime_ready` were present, so their absence was not the cause.  

**Action Guidance**:  
Install `layout_ready` before attempting `print_ready` to align with inferred dependencies. Verify if additional components are required via inspection.

### Workflow
1. [reuse skill: prerequisite-validation-installation | when: layout_ready is required | provides: prerequisite checks and sequential installation]  
2. Confirm `layout_ready` is in `available_outputs` via inspection.  
3. Install `print_ready` only after validating all prerequisites.  
4. Track work units; installation consumes one unit per step.  
5. Submit only when `print_ready` and all dependencies are confirmed in `available_outputs`.

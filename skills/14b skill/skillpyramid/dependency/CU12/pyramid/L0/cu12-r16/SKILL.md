---
name: dependency-cu12-cu12-r16
description: |
  Provisional Skill: Raster Installation Prerequisites
---

### Provisional Skill: Raster Installation Prerequisites

**Supported Rules**  
- **Observations Establish**: Installing `raster_ready` requires no prior components beyond `runtime_ready` (already present in starting_stock). The trajectory confirms successful installation of `raster_ready` via `install_raster` (step 5) without voiding the image.  
- **Untested Possibility**: Whether other components (e.g., `export_ready`, `print_ready`) have implicit dependencies on `raster_ready` or vice versa.  
- **Evidence Rules Out**: The failure at step 6 (installing `preview_ready`) was due to a **missing prerequisite**, not a flaw in `raster_ready` installation. This confirms that `preview_ready` depends on unmet conditions (e.g., missing components like `export_ready` or `layout_ready` in a different order).  

**Applicability**  
- To achieve `raster_ready`, install only `raster_ready` (no other components are required). Submit immediately after `raster_ready` is available.  
- Avoid installing unrelated components (e.g., `preview_ready`) unless their prerequisites are explicitly confirmed via `inspect`.  

**Unresolved Cases**  
- The exact prerequisite for `preview_ready` is unspecified. Future tasks should test whether `layout_ready` or `export_ready` are required for `preview_ready` before installation.  

**Preserved Inputs**  
- `runtime_ready` is a necessary base for all installations.  
- `inspect` should verify available_outputs before installing components with potential dependencies.

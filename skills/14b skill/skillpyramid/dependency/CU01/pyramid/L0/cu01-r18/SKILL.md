---
name: dependency-cu01-cu01-r18
description: |
  Provisional Skill: Screen Installation Prerequisite
---

### Provisional Skill: Screen Installation Prerequisite

**Supported Rule:**  
Installing the `Screen` component requires the `Layout` component to be installed first. This is inferred from the failure of the `install_screen` action in the trajectory, which occurred despite prior installation of `Glyph` and `Raster`, but without `Layout` being present in `available_outputs`.

**Observations:**  
- The attempt to install `screen_ready` resulted in `candidate_void` with the reason `missing_processing_prerequisite`.  
- At the time of the failed `install_screen` action, `available_outputs` included `glyph_ready`, `raster_ready`, and `runtime_ready`, but not `layout_ready`.  
- No prior installation of `Layout` was recorded in `episode_completed_operations`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** `Screen` cannot be installed without `Layout` being installed first (based on this failure).  
- **Untested:** Whether other components (e.g., `Font`, `Text`) might also be prerequisites for `Screen` in different configurations.  

**Alternative Explanations Preserved:**  
- The dependency graph may involve additional components not directly observed here.  
- The `missing_processing_prerequisite` could theoretically relate to untested dependencies (e.g., `Runtime` alone might not suffice for `Layout` installation).  

**Applicability:**  
This rule applies to work orders requiring `screen_ready` when `layout_ready` is not already present in `starting_stock`. Reordering installations to prioritize `Layout` before `Screen` is recommended to avoid voiding the image.  

**Goal Scope:**  
Focus on resolving dependencies for `Screen` by ensuring `Layout` is installed first, while preserving flexibility for other potential prerequisites.

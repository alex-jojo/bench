---
name: dependency-cu09-cu09-r16
description: |
  Provisional Skill: Raster Installation Dependency
---

### Provisional Skill: Raster Installation Dependency

**Supported Rule**:  
To install the `raster_ready` component, the `print_ready` component must be installed first. This is inferred from the failure of the `install_raster` action in the trajectory, which occurred due to a `missing_processing_prerequisite`. The available outputs at the time of the failed attempt included `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, `screen_ready`, and `text_ready`, but **not** `print_ready`. This establishes that `print_ready` is a required prerequisite for `raster_ready`.

**Applicability**:  
This rule applies when the goal is to deliver `raster_ready`. The trajectory shows that installing `raster` without first installing `print` voids the image. The initial stock included `runtime_ready`, but no other components were pre-installed. Independent installations (e.g., `font`, `glyph`, `layout`, `screen`, `text`) were attempted before `raster`, but none resolved the missing prerequisite.

**Unresolved Cases**:  
- **Untested Possibility**: The `print_ready` component might itself depend on other untested prerequisites (e.g., `layout_ready` or `export_ready`).  
- **Alternative Explanations**: The failure could theoretically stem from a missing resource (e.g., insufficient `work_units`), but the observation explicitly cites `missing_processing_prerequisite`, not a resource exhaustion error.  

**Preserved Inputs/Operations**:  
- Reuse of `runtime_ready` from `starting_stock`.  
- Independent installation of non-conflicting components (`font`, `glyph`, `layout`, `screen`, `text`).  

**Goal Scope**:  
This skill focuses on resolving the dependency chain for `raster_ready` while adhering to the constraint of using the fewest calls. Future tasks should prioritize installing `print` before `raster` to avoid voiding the image.

---
name: dependency-cu01-cu01-r18
description: |
  Provisional Skill: Screen Installation Prerequisites
---

### Provisional Skill: Screen Installation Prerequisites

**Observed Conditions**  
- The `install_screen` action failed with a `missing_processing_prerequisite` error after installing `glyph_ready` and `raster_ready`, despite `runtime_ready` being present in the starting stock.  
- The available outputs at the time of failure included `glyph_ready`, `raster_ready`, and `runtime_ready`, but `screen_ready` could not be achieved.  

**Supported Rules**  
- **Dependency Inference**: Installing `screen_ready` requires prerequisites beyond `runtime_ready`, `glyph_ready`, and `raster_ready`. At least one additional component or a specific installation order is missing.  
- **Irreversible Failure**: Attempting to install a component with unmet prerequisites permanently voids the image, as seen when `install_screen` failed.  

**Unresolved Cases**  
- **Untested Possibility**: The missing prerequisite could be another component (e.g., `layout_ready`, `export_ready`) or a dependency on the installation order of `glyph` and `raster`.  
- **Alternative Explanation**: The `runtime_ready` might require additional configuration or a prior step not explicitly documented in the starting stock.  

**Applicability**  
- Future tasks must verify all prerequisites for `screen_ready` by inspecting dependencies explicitly or testing alternative installation sequences. A single failure does not rule out other possibilities.

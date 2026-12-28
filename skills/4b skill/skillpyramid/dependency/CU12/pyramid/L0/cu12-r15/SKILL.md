---
name: dependency-cu12-cu12-r15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
To achieve the required output `raster_ready`, install the components in the sequence: `runtime`, `glyph`, `font`, `text`, then `raster`. Submit only after all components are installed.  

**Observed Conditions:**  
- The trajectory confirms that installing `runtime`, `glyph`, `font`, `text`, and `raster` in order leads to `raster_ready` being available.  
- Each installation step is valid, with no irreversible failures, and work units decrease predictably.  
- Submission is triggered once all required outputs are ready (`raster_ready` is the sole target).  

**Tested vs. Untested Possibilities:**  
- **Tested:** Installing `runtime`, `glyph`, `font`, `text`, and `raster` in sequence is validated as effective.  
- **Untested:** Installing `raster` without prior components (e.g., `runtime` or `font`) would fail due to missing prerequisites, but this scenario is not explicitly tested in the trajectory.  

**Unresolved Cases:**  
- The dependency graph between components is not fully explicit. For example, whether `raster_ready` requires `runtime` or `font` is inferred but not formally stated.  
- Alternative installation orders (e.g., `install_layout` before `install_text`) are not explored, leaving open the possibility of valid permutations.  

**Preserved Alternatives:**  
- The rule that "install only missing components" is upheld, as the trajectory installs exactly the components needed for `raster_ready`.  
- The single-use installation rule is respected, as no component is reinstalled.

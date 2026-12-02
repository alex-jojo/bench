---
name: dependency-cu01-cu01-r12
description: |
  Provisional Skill: Preview Dependency on Layout
---

### Provisional Skill: Preview Dependency on Layout

**Observed Conditions**:  
- The work order required `preview_ready`, starting with `runtime_ready` already present.  
- Installing `preview` failed with `"missing_processing_prerequisite"` after installing `glyph`, `font`, and `text`, but **without** `layout_ready` in available outputs.  

**Established Rule**:  
- `install_preview` requires `layout_ready` as a prerequisite. The attempt to install `preview` without `layout` caused irreversible failure, confirming that `layout` is a mandatory dependency for `preview`.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: `preview` cannot be installed without `layout` (evidenced by the failed attempt).  
- **Untested**: Whether other components (e.g., `raster`, `screen`) might also be prerequisites for `preview` (not addressed in this trajectory).  

**Alternative Explanations Preserved**:  
- The dependency graph may involve additional implicit prerequisites not observed here.  
- The failure could theoretically stem from a missing resource (e.g., `work_units`) rather than a missing component, but the error message explicitly cites a "missing_processing_prerequisite," pointing to a component dependency.  

**Actionable Insight**:  
Always verify that `layout_ready` is present before attempting to install `preview`. Reordering steps to install `layout` first may resolve the prerequisite issue.

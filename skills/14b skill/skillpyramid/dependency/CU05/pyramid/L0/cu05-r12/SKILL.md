---
name: dependency-cu05-cu05-r12
description: |
  Provisional Skill: Preview Dependency on Layout
---

### Provisional Skill: Preview Dependency on Layout

**Observed Conditions**:  
- The work order required `preview_ready`, starting with `runtime_ready` already present.  
- Installing `preview` directly after `glyph`, `font`, and `text` caused an irreversible failure (`candidate_void`) due to a "missing_processing_prerequisite".  
- No `layout_ready` was present in `available_outputs` at the time of the failed `install_preview` attempt.  

**Supported Rule**:  
- **`install_preview` requires `layout_ready` as a prerequisite**. The failure indicates that `layout` must be installed before `preview`, or `layout` is a dependency of `preview`.  

**Untested Possibilities**:  
- Installing `layout` before `preview` might resolve the prerequisite issue.  
- Alternative dependencies (e.g., `raster`, `screen`, or `export`) could also be involved, but no evidence supports this.  

**Evidence-Ruled-Out Cases**:  
- Installing `preview` without `layout_ready` is invalid in this context.  
- The assumption that `font`, `glyph`, and `text` alone suffice for `preview` is incorrect here.  

**Preserved Alternatives**:  
- The dependency graph may involve other components not tested here (e.g., `raster` or `runtime` interactions).  
- The failure could stem from a missing resource (e.g., `work_units`) rather than a direct dependency, though this is less likely given the error message.  

**Applicability**:  
This rule applies to this instance but requires validation in other cases where `layout_ready` is explicitly tested as a prerequisite for `preview`.

---
name: dependency-cu08-cu08-r12
description: |
  Provisional Skill: Preview Installation Dependency
---

### Provisional Skill: Preview Installation Dependency

**Observed Rule**:  
The `install_preview` tool requires the `layout_ready` output to be present before execution. Installing `preview_ready` without prior installation of `layout_ready` results in irreversible failure due to a missing processing prerequisite.

**Applicability**:  
- **Established**: The trajectory shows that attempting `install_preview` without `layout_ready` (despite having `runtime_ready`, `font_ready`, `glyph_ready`, and `text_ready`) caused the work order to end with a "missing_processing_prerequisite" error. This confirms `layout_ready` is a required prerequisite for `preview_ready`.  
- **Untested Possibility**: Other components (e.g., `raster_ready`, `pdf_ready`) might also be prerequisites for `preview_ready`, but the evidence does not rule them out.  

**Unresolved Cases**:  
- The exact set of prerequisites for `preview_ready` is not fully specified in the public context. While `layout_ready` is confirmed as required, the possibility of additional dependencies remains untested.  

**Preserved Alternatives**:  
- The failure could theoretically stem from a missing resource (e.g., insufficient `work_units`), but the error message explicitly cites a "missing_processing_prerequisite," which aligns with the observed dependency on `layout_ready`.  

**Action Guidance**:  
[reuse skill: prerequisite-validation-sequential-dependency-management | when: preview installation | provides: prerequisite validation for preview_ready]  
Reusing the standardized prerequisite validation process ensures `layout_ready` is installed before attempting `install_preview`. Verify all dependencies through the shared workflow before proceeding.

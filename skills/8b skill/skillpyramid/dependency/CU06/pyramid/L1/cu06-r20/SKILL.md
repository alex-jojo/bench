---
name: dependency-cu06-cu06-r20
description: |
  Skill: Text Installation Dependency Chain
---

### Skill: Text Installation Dependency Chain  
**Supported Rules**:  
- To achieve `text_ready`, the components `glyph_ready` and `font_ready` must be installed first.  
- Installing `text` requires prior installation of `glyph` and `font` to avoid voiding the image.  
- Independent installations (e.g., `raster`) are optional but may trigger irreversible failures if attempted after prerequisites are missing.  

**Applicability**:  
This rule applies when the target output is `text_ready` and the starting stock includes `runtime_ready`. The sequence `install_glyph → install_font → install_text` ensures the required outputs are met without voiding the image.  

**Unresolved Cases**:  
- The failure during `install_raster` suggests that installing non-target components may depend on unstated prerequisites (e.g., `raster` might require `layout` or `preview`).  
- The evidence does not confirm whether `text_ready` could be achieved without `glyph_ready` or `font_ready`, as the task succeeded before the failure.  

**Preserved Alternatives**:  
- `text_ready` might require additional components (e.g., `layout` or `pdf`) in other contexts.  
- The failure during `install_raster` could stem from resource limits (e.g., work units) rather than missing prerequisites.

### Workflow
1. [reuse skill: sequential-component-installation | when: text_required | provides: text_ready]

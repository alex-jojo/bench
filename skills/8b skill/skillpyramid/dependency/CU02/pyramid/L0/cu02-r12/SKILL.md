---
name: dependency-cu02-cu02-r12
description: |
  Provisional Skill: Dependency Verification for Preview Installation
---

### Provisional Skill: Dependency Verification for Preview Installation  
**Supported Rules**:  
1. **Prerequisite Check**: Before installing `preview_ready`, ensure all required components (e.g., `layout_ready`, `export_ready`, or others) are installed. The failure in this case confirms that `preview_ready` depends on components not included in the initial steps (Font, Glyph, Text, Runtime).  
2. **Order of Operations**: Independent installations (e.g., `install_font`, `install_glyph`) may be reordered, but critical dependencies must be resolved before attempting the final step.  

**Observations**:  
- The trajectory failed at `install_preview` due to a `missing_processing_prerequisite`, indicating a dependency gap.  
- Available outputs before failure: `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready` (no `layout_ready` or `export_ready`).  
- The starting stock included only `runtime_ready`, and no other components were pre-installed.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisite for `preview_ready` is unknown (could be `layout_ready`, `export_ready`, or another component).  
- **Evidence Rules Out**: The existing components (Font, Glyph, Text, Runtime) alone are insufficient for `preview_ready`.  

**Action Guidance**:  
Install missing prerequisites (e.g., `layout_ready` or `export_ready`) before attempting `install_preview`. Reuse completed outputs and avoid redundant steps. Submit only when all required outputs (including prerequisites) are ready.

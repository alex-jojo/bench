---
name: dependency-cu10-cu10-r20
description: |
  Skill: Text Installation Dependency Management
---

### Skill: Text Installation Dependency Management  
**Supported Rules**:  
1. **Install Required Components Sequentially**: Install dependencies for `text_ready` (e.g., `font_ready`, `glyph_ready`) before the target output.  
2. **Avoid Unnecessary Installations**: Installing components unrelated to the required output (e.g., `screen_ready`) risks voiding the image due to missing prerequisites or irrelevance.  
3. **Check Availability Before Installing**: Ensure prerequisites (e.g., `runtime_ready` from starting stock) are present before proceeding.  

**Applicability**:  
- Valid for work orders requiring `text_ready` with starting stock including `runtime_ready`.  
- Applicable when independent installations (e.g., `screen_ready`) are not part of the required output chain.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `screen_ready` be a prerequisite for `text_ready` in alternate configurations? The evidence rules this out here, but dependencies may vary by task.  
- **Alternative Explanation**: The failure might stem from a missing prerequisite for `screen_ready` (e.g., `layout_ready` or `preview_ready`), but the trajectory does not confirm this.  

**Observations**:  
- `text_ready` was achieved via `install_text` after `font_ready` and `glyph_ready`, confirming their necessity.  
- Installing `screen_ready` triggered a void, indicating it was either redundant or incompatible with the existing state.  

**Action Guidance**:  
Prioritize components directly tied to the required output. Validate prerequisites via `inspect` before installing to avoid irreversible failures.

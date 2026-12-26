---
name: dependency-cu10-cu10-r18
description: |
  Skill: Prerequisite Validation for Component Installation
---

### Skill: Prerequisite Validation for Component Installation  
**Supported Rules**:  
- **Dependency Check**: Install components only after verifying all prerequisites are met.  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image and ends the order.  
- **Reorder Independence**: Independent installations (e.g., `install_font`, `install_glyph`) may be performed in any order, but dependencies must be resolved.  

**Observations**:  
- The trajectory failed when attempting `install_screen` due to a **missing_processing_prerequisite**, indicating a prerequisite for `screen_ready` was unmet.  
- Available outputs before failure: `font_ready`, `glyph_ready`, `runtime_ready`.  
- The `install_screen` tool’s prerequisite (e.g., `layout_ready`, `text_ready`, or another unlisted dependency) was not fulfilled.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisite for `screen_ready` (e.g., `layout_ready` or `text_ready`) remains undetermined.  
- **Evidence Rules Out**: The failure was not due to resource exhaustion (work units remained at 8) or duplicate installation (no prior `screen_ready` existed).  

**Applicability**:  
This rule applies to all components with supplier-locked dependencies. Always inspect available outputs before installation to avoid irreversible failures.  

**Preserved Alternatives**:  
- The prerequisite could be a listed tool (e.g., `install_layout`) or an unlisted component.  
- The failure might also stem from an unobserved starting_stock limitation.  

**Action Guidance**:  
Use `inspect` to confirm available outputs before installing components with known dependencies. Reorder installations to satisfy prerequisites (e.g., install `layout_ready` before `screen_ready`).

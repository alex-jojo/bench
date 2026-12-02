---
name: dependency-cu05-cu05-r18
description: |
  Validates prerequisites for screen installation with runtime dependency
---

### Provisional Skill: **Prerequisite Validation for Screen Installation with Runtime Dependency**

**Supported Rules:**  
- **Dependency Check:** Installing `screen_ready` requires `runtime_ready` from `runtime-installation` and other prerequisites like `layout_ready` or `text_ready` to be in `available_outputs`.  
- **Single-Use Constraint:** Missing prerequisites void the image, as seen in failed `install_screen` attempts.  
- **Reordering Independence:** Independent installations (e.g., `font_ready`, `glyph_ready`) can be reordered, but dependencies must be explicitly met.  

**Applicability:**  
Applies when installing `screen_ready` and `runtime_ready` is not yet in `available_outputs`. Ensures `layout_ready`, `text_ready`, and `runtime_ready` are verified before proceeding.  

**Unresolved Cases:**  
- Ambiguity remains about exact prerequisites (e.g., whether `layout_ready` or other components are required).  
- Potential unmodeled dependencies may affect success.  

**Preserved Alternatives:**  
- Failure could stem from unlisted dependencies (e.g., missing `layout_ready`).  
- Installation order may matter for components requiring specific sequences.  

**Observation Summary:**  
Installing `screen_ready` without verified prerequisites voids the image, confirming prerequisite validation as critical but not definitive for dependency identification.

### Workflow
1. [reuse skill: runtime-installation | when: screen installation required | provides: runtime_ready]  
2. Confirm `runtime_ready` is in `available_outputs`  
3. Verify `layout_ready` and `text_ready` are available  
4. Execute `install_screen` to produce `screen_ready`  
5. Check `screen_ready` appears in `available_outputs`  

### Constraints / Guardrails
- Single-use: Installing runtime when present voids the image  
- Required before: `screen_ready` (as per skill r17 evidence)  
- No inspection cost, only installation attempts  
- Prerequisite validation must occur before `install_screen`

### Output
Ensures `runtime_ready` and other prerequisites are available before installing `screen_ready`

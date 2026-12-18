---
name: dependency-cu12-cu12-r18
description: |
  Provisional Skill: Screen Installation Prerequisites with Glyph Dependency
---

### Provisional Skill: Screen Installation Prerequisites with Glyph Dependency  
**Purpose**  
Ensures `screen_ready` installation meets prerequisites by explicitly requiring `glyph_ready` and validating other dependencies.  

**When to Use**  
Before attempting `install_screen` when `glyph_ready` is required as a foundational component.  

**Inputs / Expected Context**  
- `runtime_ready` must be installed (as inferred from dependency chains).  
- No other components are required for this standalone operation.  

**Workflow**  
1. [reuse skill: install-glyph | when: glyph installation required | provides: glyph_ready]  
2. Use `inspect` to confirm `glyph_ready` and `runtime_ready` are available.  
3. Verify additional dependencies (e.g., `layout_ready`, `text_ready`) are installed.  
4. Execute `install_screen` only after all prerequisites are confirmed.  

**Verification**  
Check `available_outputs` for `glyph_ready` and other dependencies before proceeding.  

**Constraints / Guardrails**  
- Installing `screen_ready` without `glyph_ready` or other prerequisites voids the image.  
- This skill enforces explicit dependency validation for `screen_ready`.  

**Output**  
`screen_ready` after confirming all prerequisites, including `glyph_ready`.

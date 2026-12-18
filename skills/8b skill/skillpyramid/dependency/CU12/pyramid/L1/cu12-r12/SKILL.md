---
name: dependency-cu12-cu12-r12
description: |
  Provisional Skill: Preview Installation Prerequisites with Glyph Dependency
---

### Provisional Skill: Preview Installation Prerequisites with Glyph Dependency  
**Purpose**  
Ensures preview installation prerequisites are met by explicitly requiring glyph installation before proceeding with text, font, or layout workflows.  

**When to Use**  
Before installing `preview_ready` when `glyph_ready` is a required prerequisite for text, font, or layout components.  

**Inputs / Expected Context**  
- `runtime_ready` must be installed first (as inferred from dependency chains).  
- `install-glyph` must be executed to produce `glyph_ready` before proceeding.  

**Workflow**  
1. Use `inspect` to confirm `runtime_ready` is available.  
2. [reuse skill: install-glyph | when: glyph_ready is needed | provides: glyph_ready]  
3. Verify `glyph_ready` is in `available_outputs` before proceeding.  
4. Install `text_ready`, `font_ready`, or `layout_ready` as required for preview workflows.  
5. Confirm all prerequisites are fulfilled before attempting `preview_ready` installation.  

**Verification**  
Check `available_outputs` for `glyph_ready`, `text_ready`, `font_ready`, or `layout_ready` after installation.  

**Constraints / Guardrails**  
- Installing `preview_ready` without `glyph_ready` voids the image.  
- This skill enforces dependency order to prevent irreversible failures.  
- Reuse of `install-glyph` ensures atomic glyph installation before higher-level tasks.  

**Output**  
`glyph_ready`, `text_ready`, `font_ready`, or `layout_ready` for use in preview workflows.

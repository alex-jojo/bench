---
name: dependency-cu12-cu12-r20
description: |
  Provisional Skill: Text Installation Dependency with Glyph Reuse
---

### Provisional Skill: Text Installation Dependency with Glyph Reuse  
**Purpose**  
Achieve `text_ready` by reusing the `install-glyph` skill for glyph installation, then installing `font_ready` and `text_ready` sequentially.  

**When to Use**  
When `text_ready` is required and `runtime_ready` is available in the starting stock.  

**Inputs / Expected Context**  
- `runtime_ready` must be installed first (as inferred from dependency chains).  
- No other components are required for this standalone operation.  

**Workflow**  
1. [reuse skill: install-glyph | when: glyph installation required | provides: glyph_ready]  
2. Execute `install_font` to produce `font_ready`.  
3. Execute `install_text` to produce `text_ready`.  

**Verification**  
Check `available_outputs` for `glyph_ready`, `font_ready`, and `text_ready` in sequence.  

**Constraints / Guardrails**  
- Installing `glyph_ready` without `runtime_ready` voids the image.  
- This skill assumes `install-glyph` is available and correctly installed.  
- Reuse of `install-glyph` makes this skill narrower than the original, focused solely on text installation.  

**Output**  
`text_ready` for use in workflows requiring text rendering.

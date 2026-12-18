---
name: dependency-cu12-cu12-r04
description: |
  Installs Font components while reusing the shared Glyph installation capability for font, text, and layout workflows.
---

### Provisional Skill: Font Installation Dependency  
**Purpose**  
Installs Font components while reusing the shared Glyph installation capability for font, text, and layout workflows.  

**When to Use**  
When installing `font_ready` after ensuring `glyph_ready` (via reused skill) and `text_ready` are available. Independent installations like `runtime_ready` or `preview_ready` can occur in parallel.  

**Inputs / Expected Context**  
- `runtime_ready` must be installed first (as inferred from dependency chains).  
- `glyph_ready` is provided via reused skill `install-glyph`.  
- `text_ready` must be available for font installation.  

**Workflow**  
1. Use `inspect` to confirm `runtime_ready` and `text_ready` are available.  
2. [reuse skill: install-glyph | when: font installation | provides: glyph_ready]  
3. Execute `install_font` to produce `font_ready`.  
4. Reuse `font_ready` as a prerequisite for higher-level tasks.  

**Verification**  
Check `available_outputs` for `glyph_ready` (from reused skill) and `font_ready` after installation.  

**Constraints / Guardrails**  
- Installing `font_ready` without `glyph_ready` or `text_ready` voids the image.  
- `install-glyph` must succeed before proceeding to `install_font`.  
- This skill cannot be reordered with other installations without violating prerequisite constraints.  

**Output**  
`font_ready` for use in layout, export, or other dependent workflows.

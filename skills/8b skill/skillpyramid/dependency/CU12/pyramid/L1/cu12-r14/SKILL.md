---
name: dependency-cu12-cu12-r14
description: |
  Provisional Skill: Print Installation Requires Preview Component and Glyph Foundation
---

### Provisional Skill: Print Installation Requires Preview Component and Glyph Foundation  
**Purpose**  
Installs required components for print workflow, including glyph foundation and preview dependency.  

**When to Use**  
When executing print installation workflows that require glyph-based rendering and preview components.  

**Inputs / Expected Context**  
- `runtime_ready` must be installed first (as inferred from dependency chains).  
- No other components are required for this standalone operation.  

**Workflow**  
1. [reuse skill: install-glyph | when: glyph foundation | provides: glyph_ready]  
2. Use `inspect` to confirm `runtime_ready` is available.  
3. Execute `install_text` to produce `text_ready` (requires `glyph_ready`).  
4. Execute `install_layout` to produce `layout_ready` (requires `font_ready`).  
5. Execute `install_font` to produce `font_ready` (requires `text_ready`).  
6. Execute `install_print` to produce `print_ready` (requires `preview_ready`).  

**Verification**  
Check `available_outputs` for `glyph_ready`, `text_ready`, `layout_ready`, `font_ready`, and `print_ready` after installation.  

**Constraints / Guardrails**  
- Installing `print_ready` without `preview_ready` voids the image.  
- Installing `glyph_ready` without `runtime_ready` voids the image.  
- This skill is atomic and cannot be reordered with other installations.  

**Output**  
`print_ready` for use in print workflows, with glyph and preview dependencies satisfied.

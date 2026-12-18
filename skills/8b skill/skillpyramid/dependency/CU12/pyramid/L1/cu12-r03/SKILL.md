---
name: dependency-cu12-cu12-r03
description: |
  Font Installation Workflow requiring glyph prerequisites
---

### Font Installation Workflow  
**Purpose**  
Installs the Font component (`font_ready`) after ensuring `glyph_ready` is available through a reusable glyph installation process.

**When to Use**  
Use this skill when `runtime_ready` and `glyph_ready` are required as prerequisites for `font_ready`, and `font_ready` is the sole target output.

**Inputs / Expected Context**  
- `runtime_ready` must be present in `available_outputs` to enable glyph installation.  
- No other outputs are required for this workflow.  

**Workflow**  
1. Use `inspect` to confirm `runtime_ready` is available in `available_outputs`.  
2. [reuse skill: install-glyph | when: runtime_ready | provides: glyph_ready] to install the Glyph component.  
3. Execute `[reuse skill: install_font | when: glyph is needed | provides: font_ready]` to install the Font component.  
4. Submit via `submit_installation` once `font_ready` is available.  

**Verification**  
Check `available_outputs` for `font_ready` after installation to confirm success.  

**Constraints / Guardrails**  
- Installing `font_ready` without `glyph_ready` permanently voids the image.  
- The `install-glyph` reuse reference must succeed before installing `font_ready`.  
- This skill is atomic and must be used exactly once in the correct sequence.  
- Cannot be reordered with other installations without violating prerequisite constraints.

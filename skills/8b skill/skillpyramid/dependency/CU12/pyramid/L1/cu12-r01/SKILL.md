---
name: dependency-cu12-cu12-r01
description: |
  Sequential Component Installation for Export Readiness with Glyph Reuse
---

### Provisional Skill: Sequential Component Installation for Export Readiness  
**Purpose**  
Achieve `export_ready` by sequentially installing components with explicit reuse of the `install-glyph` skill for glyph readiness.

**When to Use**  
Use this skill when installing `export_ready` requires a dependency chain starting with `runtime_ready` and including `glyph_ready` as a prerequisite.

**Inputs / Expected Context**  
- `runtime_ready` must be present in `available_outputs` before executing this skill.  
- No other components are pre-installed.  

**Workflow**  
1. Use `inspect` to confirm `runtime_ready` is available.  
2. [reuse skill: install-glyph | when: runtime_ready | provides: glyph_ready]  
3. Install `font_ready` using `install_font`.  
4. Install `layout_ready` using `install_layout`.  
5. Install `pdf_ready` using `install_pdf`.  
6. Install `export_ready` using `install_export`.  

**Verification**  
Check `available_outputs` for `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, and `export_ready` after each step to confirm sequential success.  

**Constraints / Guardrails**  
- Installing `glyph_ready` without `runtime_ready` permanently voids the image.  
- This skill enforces the observed sequence due to prerequisite dependencies.  
- Cannot reorder installations without violating prerequisite constraints.  

**Output**  
A fully assembled work image with `export_ready` and all intermediate components (`glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`) installed in sequence.

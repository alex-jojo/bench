---
name: dependency-cu12-cu12-r10
description: |
  PDF Installation Prerequisites with Glyph Dependency
---

### Provisional Skill: PDF Installation Prerequisites with Glyph Dependency  
**Purpose**  
Installs prerequisites for `pdf_ready` while leveraging the shared `install-glyph` operation for glyph-based rendering.  

**When to Use**  
When installing `pdf_ready` and ensuring all foundational components (including glyphs) are available.  

**Inputs / Expected Context**  
- `runtime_ready` must be installed first (as inferred from dependency chains).  
- `glyph_ready` is required as a prerequisite for `pdf_ready` workflows.  

**Workflow**  
1. Use `inspect` to confirm `runtime_ready` is available.  
2. [reuse skill: install-glyph | when: runtime_ready | provides: glyph_ready] to produce `glyph_ready`.  
3. Verify `glyph_ready` is in `available_outputs` before proceeding with `pdf_ready` dependencies.  
4. Install required components like `layout_ready`, `text_ready`, or `raster_ready` as needed.  

**Verification**  
Check `available_outputs` for `glyph_ready` and other prerequisites after installation.  

**Constraints / Guardrails**  
- Installing `pdf_ready` without `glyph_ready` or other prerequisites voids the image.  
- This skill depends on the atomic `install-glyph` operation for foundational glyph installation.  

**Output**  
`glyph_ready` and other prerequisites for `pdf_ready` workflows.

---
name: dependency-cu07-cu07-r09
description: |
  Installs PDF-ready output with shared runtime-glyph sequence
---

### Provisional Skill: PDF Installation Sequence and Dependencies

**Purpose**  
Installs `pdf_ready` after prerequisite components, reusing the critical `runtime → glyph` sequence from a shared atomic skill.

**When to Use**  
Use this sequence when installing `pdf_ready` requires prior `runtime_ready` and `glyph_ready` components, as mandated by dependency rules.

**Inputs / Expected Context**  
- `runtime_ready` and `glyph_ready` must be available via the shared sequence or directly installed.  
- All other prerequisites (`font_ready`, `text_ready`, `layout_ready`, `raster_ready`) must be present or installable.  

**Workflow**  
1. [reuse skill: runtime-glyph-installation | when: installing runtime and glyph | provides: runtime_ready and glyph_ready]  
2. Install `font_ready` using `install_font`  
3. Install `text_ready` using `install_text`  
4. Install `layout_ready` using `install_layout`  
5. Install `raster_ready` using `install_raster`  
6. Install `pdf_ready` using `install_pdf` after confirming all prerequisites are available  

**Verification**  
- Confirm `pdf_ready` is in `available_outputs`  
- Validate all prerequisite components (runtime, glyph, font, text, layout, raster) are present  
- Ensure no irreversible failures occurred during installation  

**Constraints / Guardrails**  
- The `runtime → glyph` sequence must be completed before installing other components  
- Installing `pdf_ready` without all prerequisites voids the image  
- Do not reorder steps; prerequisites must be installed in the specified sequence  

**Output**  
Provides `pdf_ready` for use in final submission, with all required dependencies satisfied through shared atomic operations

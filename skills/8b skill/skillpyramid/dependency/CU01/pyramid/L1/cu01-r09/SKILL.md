---
name: sequential-pdf-installation
description: |
  Installs components sequentially to achieve PDF readiness, reusing runtime installation
---

### Skill: Sequential PDF Installation with Runtime Prerequisite

**Purpose**  
Installs components in a specific order to produce `pdf_ready`, reusing the `runtime-installation` skill for prerequisite setup.

**When to Use**  
- When installing `pdf_ready` after ensuring `runtime_ready` is available via `runtime-installation`.  
- For workflows requiring `layout_ready`, `text_ready`, `font_ready`, `glyph_ready`, and `pdf_ready` in sequence.  

**Inputs / Expected Context**  
- `starting_stock` must not include `runtime_ready` (handled by `runtime-installation`).  
- No conflicting dependencies (e.g., `runtime_ready` must not already be in `available_outputs`).  

**Workflow**  
1. [reuse skill: runtime-installation | when: installing runtime | provides: runtime_ready]  
2. Execute `install_glyph` to produce `glyph_ready`.  
3. Execute `install_font` to produce `font_ready`.  
4. Execute `install_text` to produce `text_ready`.  
5. Execute `install_layout` to produce `layout_ready`.  
6. Execute `install_pdf` to produce `pdf_ready`.  
7. Verify all outputs via `inspect` before submission.  

**Verification**  
- Confirm `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready` are in `available_outputs`.  
- Ensure no irreversible failures (e.g., `candidate_void`) occur during installation.  

**Constraints / Guardrails**  
- Single-use installation: Reinstalling `runtime` after `runtime_ready` is already present voids the image.  
- Mandatory prerequisite: `runtime_ready` must be available before installing `glyph`, `font`, etc.  
- No resource constraints: This step consumes 5 work units (excluding `runtime-installation`).  

**Output**  
- `pdf_ready`: Confirmed availability in `available_outputs` after successful installation.

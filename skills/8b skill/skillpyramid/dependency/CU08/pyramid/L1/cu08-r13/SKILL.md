---
name: dependency-cu08-cu08-r13
description: |
  Installs print-ready components by reusing a shared core dependency chain
---

### Provisional Skill: Sequential Component Installation for Print Readiness  

**Purpose**  
Installs print-ready components by reusing a shared core dependency chain and finalizing with print installation.  

**When to Use**  
When print_ready output is required after installing runtime, glyph, font, text, layout, raster, and pdf components in sequence.  

**Inputs / Expected Context**  
- Starting stock with no pre-installed components  
- Available work units for installation steps  
- No prior installation of the seven shared components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: install shared components | provides: runtime, glyph, font, text, layout, raster, pdf]  
2. Install `print_ready` using `install_print`  

**Verification**  
Confirm all seven shared components are in `available_outputs` from the reused skill, then verify `print_ready` is installed last. Submission is only valid when all required outputs (shared components + print_ready) are present.  

**Constraints / Guardrails**  
- Strict installation order: skipping or reordering steps voids the image  
- Each component must be installed exactly once  
- Missing prerequisites at any step causes irreversible failure  

**Output**  
All seven shared components (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `raster_ready`, `pdf_ready`) and `print_ready` ready for use in downstream tasks

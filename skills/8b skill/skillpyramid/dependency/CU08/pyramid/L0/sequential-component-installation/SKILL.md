---
name: sequential-component-installation
description: |
  Installs foundational components required for multiple outputs
---

### Core Component Installation

**Purpose**  
Installs runtime, glyph, font, text, layout, raster, and pdf components in a defined sequence to satisfy prerequisites for higher-level outputs.

**When to Use**  
Before installing export, print, screen, or other dependent components that require these foundational elements.

**Inputs / Expected Context**  
- Starting stock with no pre-installed components  
- Available work units for installation steps  
- No prior installation of the seven shared components  

**Workflow**  
[reuse skill: sequential-component-installation | when: core components required | provides: runtime, glyph, font, text, layout, raster, pdf]  
1. Install `runtime_ready` using `install_runtime`  
2. Install `glyph_ready` using `install_glyph`  
3. Install `font_ready` using `install_font`  
4. Install `text_ready` using `install_text`  
5. Install `layout_ready` using `install_layout`  
6. Install `raster_ready` using `install_raster`  
7. Install `pdf_ready` using `install_pdf`  

**Verification**  
Confirm all seven components are in `available_outputs` before proceeding to higher-level installations. Submission is only valid when all shared components are installed.

**Constraints / Guardrails**  
- Strict installation order: skipping or reordering steps voids the image  
- Each component must be installed exactly once  
- Missing prerequisites at any step causes irreversible failure  

**Output**  
All seven shared components (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `raster_ready`, `pdf_ready`) ready for use in downstream tasks

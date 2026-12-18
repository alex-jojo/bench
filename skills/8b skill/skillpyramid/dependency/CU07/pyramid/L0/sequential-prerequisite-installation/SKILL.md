---
name: sequential-prerequisite-installation
description: |
  Installs components in a fixed sequence to satisfy dependency chains before final output.
---

### Sequential Prerequisite Installation
**Purpose**  
Installs components in a specific sequence to meet prerequisite requirements for downstream tasks.

**When to Use**  
Use this skill when installing components in the order: glyph → font → text → layout → raster → pdf → export to ensure all dependencies are satisfied before proceeding to the final output.

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. Install `glyph` to produce `glyph_ready`.  
2. Install `font` to produce `font_ready`.  
3. Install `text` to produce `text_ready`.  
4. Install `layout` to produce `layout_ready`.  
5. Install `raster` to produce `raster_ready`.  
6. Install `pdf` to produce `pdf_ready`.  
7. Install `export` to produce `export_ready`.  

**Verification**  
- Confirm that each component is installed in the specified order.  
- Ensure `export_ready` is the final output after all steps are completed.  

**Constraints / Guardrails**  
- Each component must be installed exactly once and in the specified sequence.  
- Skipping any step or reordering components voids the image and ends the order.  
- Ensure sufficient work units are available for all installation steps.  

**Output**  
- All components (glyph, font, text, layout, raster, pdf, export) are installed in sequence, leading to `export_ready` as the final output.

[reuse skill: sequential-prerequisite-installation | when: glyph → font → text → layout → raster → pdf → export | provides: sequential-prerequisite-installation]

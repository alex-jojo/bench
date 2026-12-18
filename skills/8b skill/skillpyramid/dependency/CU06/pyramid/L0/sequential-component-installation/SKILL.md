---
name: sequential-component-installation
description: |
  Installs components in a predefined order to satisfy prerequisite dependencies for higher-level components
---

### Sequential Component Installation

**Purpose**  
Installs components in a predefined order to satisfy prerequisite dependencies for higher-level components.

**When to Use**  
When installing a target component (e.g., export, font, layout) that requires foundational components to be installed in a specific sequence.

**Inputs / Expected Context**  
- `starting_stock` contains `runtime_ready`  
- `available_outputs` includes previously installed components  

**Workflow**  
1. [reuse skill: install_runtime | when: runtime_required | provides: runtime_ready]  
2. [reuse skill: install_glyph | when: glyph_required | provides: glyph_ready]  
3. [reuse skill: install_font | when: font_required | provides: font_ready]  
4. [reuse skill: install_text | when: text_required | provides: text_ready]  
5. [reuse skill: install_layout | when: layout_required | provides: layout_ready]  
6. [reuse skill: install_pdf | when: pdf_required | provides: pdf_ready]  
7. [reuse skill: install_export | when: export_required | provides: export_ready]  
8. [reuse skill: install_preview | when: preview_required | provides: preview_ready]  
9. [reuse skill: install_print | when: print_required | provides: print_ready]  
10. [reuse skill: install_raster | when: raster_required | provides: raster_ready]  
11. [reuse skill: install_screen | when: screen_required | provides: screen_ready]  

**Verification**  
Confirm `available_outputs` contains all installed components in the specified order before proceeding to the target component.

**Constraints / Guardrails**  
- Installing a component with missing prerequisites voids the image.  
- Each component must be installed exactly once in sequence.  
- Reuse references ensure dependency chain integrity.  

**Output**  
A fully installed dependency chain of components (runtime → glyph → font → text → layout → pdf → export → preview → print → raster → screen) ready for target-specific workflows.

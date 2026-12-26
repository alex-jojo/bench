---
name: dependency-cu01-cu01-r01
description: |
  Provisional Skill: Component Installation Order for Export Readiness
---

### Provisional Skill: Component Installation Order for Export Readiness

**Observed Rule**:  
The Export component requires prior installation of Runtime, Glyph, Font, Text, Layout, and PDF components in the observed sequence. The trajectory shows these installations occurred in a specific order before Export was installed, suggesting potential dependencies (e.g., Runtime as a base layer, PDF as a prerequisite for Export).

**Applicability**:  
- Install components in a sequence that builds foundational layers (Runtime, Glyph, Font, Text) before higher-level dependencies (Layout, PDF).  
- Ensure all components listed in `available_outputs` are installed before attempting Export.  
- Submit only when `export_ready` is confirmed via inspection.  

**Unresolved Cases**:  
- No evidence confirms whether components like `preview_ready` or `print_ready` are required for Export.  
- Alternative installation orders (e.g., skipping `glyph_ready` or `text_ready`) are untested and could be valid if dependencies differ.  
- The example does not rule out parallel installation of independent components (e.g., `font_ready` and `raster_ready`).  

**Preserved Explanations**:  
- The observed sequence may reflect supplier-specific dependencies, not universal rules.  
- A failed attempt to install Export before PDF would invalidate the image, but this was not tested here.  
- Work units and call limits constrain optimal ordering but are not directly tied to technical dependencies.

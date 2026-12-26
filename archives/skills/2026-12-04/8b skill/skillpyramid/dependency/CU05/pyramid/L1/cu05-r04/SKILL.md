---
name: dependency-cu05-cu05-r04
description: |
  Provisional Skill: Component Installation Sequence and Dependency Validation with Runtime Prerequisite
---

### Provisional Skill: Component Installation Sequence and Dependency Validation  
**Supported Rules:**  
1. [reuse skill: runtime-installation | when: runtime_not_installed | provides: runtime_ready]  
   Ensure `runtime_ready` is available before installing components requiring it (export, layout, glyph, pdf, print, raster, screen, text).  
2. **Sequential Installation:** Install components in an order that avoids voiding the image (e.g., install `glyph_ready`, `font_ready`, and `text_ready` before attempting other components).  
3. **Dependency Prerequisites:** Installing a component requires all its dependencies to be present. For example, `pdf_ready` may depend on components not installed in this trajectory (e.g., `layout_ready` or `export_ready`).  
4. **Single-Use Constraint:** Installing a component that is already ready or missing prerequisites voids the image, ending the order.  

**Applicability:**  
- Valid for workflows requiring `font_ready` as a target output.  
- Applicable when starting stock lacks `runtime_ready` (as confirmed by skills requiring its installation).  

**Unresolved Cases:**  
- The failure of `install_pdf` in this trajectory could stem from an untested possibility (e.g., `pdf_ready` depends on an unstated component like `layout_ready` or `export_ready`).  
- The evidence rules out installing `pdf_ready` without its prerequisites, but does not confirm which specific dependencies are required.  

**Alternative Explanations:**  
- The `pdf_ready` installation failure might be due to insufficient work units (reduced from 11 to 7 during the trajectory).  
- The `pdf_ready` component could have a hidden dependency (e.g., `raster_ready` or `preview_ready`) not addressed in this case.  

**Caveat:** This skill is derived from a single trajectory and cannot establish universal rules. Always verify dependencies before installation.

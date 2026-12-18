---
name: dependency-cu08-cu08-r11
description: |
  Finalizes preview readiness by reusing core component installation sequence
---

### Provisional Skill: Sequential Component Installation for Preview Readiness  
**Purpose**  
Installs core components and finalizes preview readiness by reusing a shared atomic capability for foundational installations.

**When to Use**  
When preview_ready is required after installing runtime, glyph, font, text, layout, raster, and pdf components.

**Inputs / Expected Context**  
- Starting stock with no pre-installed components  
- Available work units for installation steps  
- No prior installation of the seven shared components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: installing core components | provides: runtime, glyph, font, text, layout, raster, pdf]  
2. Install `screen_ready` using `install_screen`  
3. Install `preview_ready` using `install_preview`  
4. Submit installation  

**Verification**  
Confirm `preview_ready` is in `available_outputs` before submission. Validate that all seven shared components are installed via the reused skill.  

**Constraints / Guardrails**  
- Strict installation order: skipping or reordering steps voids the image  
- Core components must be installed via the shared skill  
- Missing prerequisites at any step causes irreversible failure  

**Output**  
`preview_ready` capability achieved through core component installation and final steps

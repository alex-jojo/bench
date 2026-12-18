---
name: dependency-cu08-cu08-r03
description: |
  Installs the `Font` component after executing the shared component installation sequence
---

### Font Installation with Dependencies

**Purpose**  
Installs the `Font` component after ensuring all prerequisite components are in place via a shared installation sequence.

**When to Use**  
When `Font` installation is required and the shared component sequence must be executed first.

**Inputs / Expected Context**  
- Starting stock with no pre-installed components  
- Available work units for installation steps  
- No prior installation of the shared components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: font installation required | provides: runtime, glyph, font, text, layout, raster, pdf]  
2. Confirm `font_ready` is in `available_outputs` before proceeding to downstream tasks  

**Verification**  
Check that `font_ready` is present in `available_outputs` and that no installation steps were voided.  

**Constraints / Guardrails**  
- Strict dependency enforcement: skipping the shared sequence voids the image  
- Font installation is only valid after all prerequisites are installed via the shared sequence  

**Output**  
`font_ready` component ready for use in downstream tasks

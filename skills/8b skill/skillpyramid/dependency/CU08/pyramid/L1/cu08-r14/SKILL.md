---
name: dependency-cu08-cu08-r14
description: |
  Installs `print_ready` only after all foundational components are installed via a shared sequence
---

### Provisional Skill: Print Installation Dependency  
**Purpose**  
Installs `print_ready` only after all foundational components are installed via a shared sequence.

**When to Use**  
When `print_ready` is required and all shared components (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `raster_ready`, `pdf_ready`) must be installed first.

**Inputs / Expected Context**  
- Starting stock with no pre-installed components  
- Available work units for installation steps  
- No prior installation of the seven shared components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: print installation | provides: runtime, glyph, font, text, layout, raster, pdf]  
2. Install `print_ready` using `install_print`  

**Verification**  
Confirm all seven shared components and `print_ready` are in `available_outputs` before submission.  

**Constraints / Guardrails**  
- Strict dependency: shared components must be installed first  
- Missing any shared component voids the image  
- `install_print` fails without `layout_ready` (ensured by shared sequence)  

**Output**  
`print_ready` available for use, with all prerequisite components installed

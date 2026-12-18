---
name: dependency-cu06-cu06-r04
description: |
  Installs `font_ready` by leveraging a predefined sequential dependency chain starting from `runtime_ready`
---

### Provisional Skill: Font Installation Dependency  
**Purpose**  
Installs `font_ready` by leveraging a predefined sequential dependency chain starting from `runtime_ready`.

**When to Use**  
When `font_ready` is the target output and `runtime_ready` is already available in the image.

**Inputs / Expected Context**  
- `starting_stock` contains `runtime_ready`  
- `available_outputs` includes previously installed components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: font_required | provides: font_ready]  

**Verification**  
Confirm `font_ready` is in `available_outputs` and no unnecessary components (e.g., `pdf_ready`) were installed.  

**Constraints / Guardrails**  
- Only install components required for `font_ready` (runtime → glyph → font).  
- Reuse the shared sequential installation process to avoid redundant steps.  
- Do not install higher-level components (e.g., text, layout) unless explicitly needed.  

**Output**  
`font_ready` installed via the validated dependency chain, with no extraneous component installations.

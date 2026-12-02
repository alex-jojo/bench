---
name: dependency-cu06-cu06-r03
description: |
  Font Installation with Prerequisite Validation
---

### Font Installation with Prerequisite Validation  
**Purpose**  
Installs the `font` component after validating prerequisites using a shared dependency validation process.  

**When to Use**  
When installing `font_ready` and ensuring prerequisites like `runtime_ready` and `glyph_ready` are met through sequential dependency resolution.  

**Inputs / Expected Context**  
- `available_outputs` containing `runtime_ready` and `glyph_ready`  
- `starting_stock` with initial components  
- `work_units` remaining for installation  

**Workflow**  
1. [reuse skill: prerequisite-validation-installation | when: validating font dependencies | provides: sequential prerequisite checks]  
2. Install `install_font` to produce `font_ready` after confirming `runtime_ready` and `glyph_ready` are in `available_outputs`.  

**Verification**  
- Confirm `font_ready` is in `available_outputs` after installation.  
- Validate that prerequisites were checked before installation.  

**Constraints / Guardrails**  
- Installing `font` without `runtime_ready` or `glyph_ready` voids the image.  
- Work units are consumed for installation; insufficient units prevent completion.  

**Output**  
- `font_ready` produced through validated dependency chain  
- Ensured image integrity via prerequisite validation

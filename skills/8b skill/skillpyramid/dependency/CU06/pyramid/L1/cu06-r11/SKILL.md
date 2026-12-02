---
name: dependency-cu06-cu06-r11
description: |
  Sequential Component Installation for Preview Readiness with Prerequisite Validation
---

### Sequential Component Installation for Preview Readiness with Prerequisite Validation  

**Purpose**  
Installs components in a validated sequence to achieve `preview_ready`, delegating prerequisite checks to a shared atomic skill.  

**When to Use**  
For work orders requiring `preview_ready` as the final output, after validating prerequisites through the shared dependency validation skill.  

**Inputs / Expected Context**  
- `available_outputs` containing pre-installed components  
- `starting_stock` with initial components  
- `work_units` remaining for installation steps  
- A validated dependency chain confirmed by `[reuse skill: prerequisite-validation-installation | when: dependency-check | provides: sequential-validation]`  

**Workflow**  
1. **Reuse Prerequisite Validation**: Trigger `[reuse skill: prerequisite-validation-installation | when: dependency-check | provides: sequential-validation]` to ensure `runtime_ready`, `glyph_ready`, `font_ready`, and `screen_ready` are present and installed in validated order.  
2. **Install Preview**: After validation confirms prerequisites, install `preview` using `install_preview` to produce `preview_ready`.  
3. **Submission**: Submit only when `preview_ready` is explicitly in `available_outputs` and no prerequisites are missing.  

**Verification**  
- Confirm `preview_ready` is in `available_outputs` after installation.  
- Validate that the shared prerequisite validation skill executed successfully before installing `preview`.  

**Constraints / Guardrails**  
- Installing `preview` without validated prerequisites voids the image.  
- Reordering components is allowed only if dependencies are explicitly satisfied via the shared validation skill.  
- Work units are consumed per installation; insufficient units prevent further steps.  

**Output**  
- `preview_ready` as the final output  
- A validated dependency chain ensuring no irreversible failures through the shared prerequisite validation skill

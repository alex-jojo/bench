---
name: dependency-cu06-cu06-r18
description: |
  Ensures screen readiness through validated dependency installation
---

### Installation Dependency Resolution for Screen Readiness

**Purpose**  
Guarantees `screen_ready` is installed only after all prerequisites are validated and resolved through sequential dependency checks.

**When to Use**  
When installing `screen_ready` and ensuring no prerequisite components (e.g., `layout_ready`, `text_ready`) are missing from `available_outputs`.

**Inputs / Expected Context**  
- `available_outputs` containing pre-installed components  
- `starting_stock` with initial components  
- `work_units` remaining for installation steps  

**Workflow**  
1. [reuse skill: prerequisite-validation-installation | when: validating prerequisites | provides: sequential dependency resolution]  
2. Install `screen_ready` directly using `install_screen`.  
3. Submit only when `screen_ready` is in `available_outputs` and no prerequisites are missing.  

**Verification**  
- Confirm `screen_ready` is installed without prerequisite voids.  
- Validate submission occurs only after all dependencies are satisfied.  

**Constraints / Guardrails**  
- Installing `screen_ready` with missing prerequisites voids the image.  
- Work units are consumed per installation; insufficient units prevent submission.  

**Output**  
- `screen_ready` installed in `available_outputs`  
- Validated dependency chain ensuring no irreversible failures

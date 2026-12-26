---
name: dependency-cu06-cu06-r13
description: |
  Sequential Print Component Installation with Prerequisite Validation
---

### Sequential Print Component Installation with Prerequisite Validation  
**Purpose**  
Installs the Print component (`print_ready`) through validated dependency resolution, ensuring prerequisites are met before installation.  

**When to Use**  
When installing `print_ready` requiring prerequisites like `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `raster_ready`.  

**Inputs / Expected Context**  
- `available_outputs` containing pre-installed components  
- `starting_stock` with initial components  
- `work_units` for installation steps  

**Workflow**  
1. [reuse skill: prerequisite-validation-installation | when: print_ready | provides: sequential installation]  
2. Confirm `print_ready` is added to `available_outputs` after dependency validation.  
3. Submit when all required outputs (including `print_ready`) are present.  

**Verification**  
- Validate `print_ready` appears in `available_outputs` after installation.  
- Confirm submission occurs only when all dependencies are satisfied.  

**Constraints / Guardrails**  
- Installing `print_ready` with missing prerequisites voids the image.  
- Work units are consumed per installation; insufficient units prevent completion.  

**Output**  
- `available_outputs` with `print_ready` and validated dependencies  
- Successful submission when all prerequisites are met

---
name: dependency-cu07-cu07-r04
description: |
  Skill: Font Installation Dependency and Prerequisite Validation
---

### Skill: Font Installation Dependency and Prerequisite Validation  
**Purpose**  
Validates prerequisites for Font installation and ensures sequence compliance with shared atomic operations.  

**When to Use**  
Use this skill when the target output is `font_ready`, and the starting stock includes `runtime_ready`.  

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. [reuse skill: sequential-prerequisite-installation | when: runtime_ready | provides: sequence of prerequisites]  
2. Confirm `font_ready` is achieved as part of the prerequisite sequence.  
3. Allow parallel installations of independent components (e.g., `text_ready`).  

**Verification**  
- Confirm `font_ready` is produced after `glyph_ready` and `runtime_ready`.  
- Ensure no prerequisites are skipped or reordered.  

**Constraints / Guardrails**  
- Skipping any step or reordering components voids the image and ends the order.  
- Ensure sufficient work units are available for all installation steps.  

**Output**  
- `font_ready` is achieved through the shared prerequisite sequence.  
- Independent installations (e.g., `text_ready`) can proceed in parallel.

---
name: dependency-cu07-cu07-r14
description: |
  Skill: Print Installation Dependency with Sequential Prerequisite Reuse
---

### Skill: Print Installation Dependency  
**Purpose**  
Installs `print_ready` after ensuring all prerequisites are met via a shared sequential installation workflow.  

**When to Use**  
Use this skill when `print_ready` is required, leveraging a validated prerequisite sequence to avoid missing dependencies.  

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. [reuse skill: sequential-prerequisite-installation | when: glyph → font → text → layout → raster → pdf → export | provides: sequential prerequisite installation]  
2. Install `print_ready` only if `export_ready` is confirmed.  

**Verification**  
- Confirm `export_ready` is installed via the shared sequence.  
- Validate `print_ready` is installed successfully.  

**Constraints / Guardrails**  
- The shared sequence must complete fully before proceeding.  
- Skipping any step or reordering components voids the image.  
- Ensure sufficient work units for all installation steps.  

**Output**  
- `print_ready` installed only after all prerequisites (including `export_ready`) are satisfied.

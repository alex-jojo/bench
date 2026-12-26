---
name: dependency-cu01-cu01-r13
description: |
  Installs Print Component After Ensuring Runtime Prerequisite
---

### Provisional Skill: Print Component Installation with Runtime Dependency

**Purpose**  
Installs the `print_ready` component after verifying the mandatory `runtime_ready` prerequisite through the `runtime-installation` skill.

**When to Use**  
- When installing `print_ready` and ensuring `runtime_ready` is available via the `runtime-installation` skill.  
- After confirming `runtime_ready` is in `available_outputs` through explicit installation.  

**Inputs / Expected Context**  
- `starting_stock` must not include `runtime_ready` (supplier-locked component requiring explicit installation).  
- `runtime_ready` must not already be in `available_outputs` (single-use installation constraint).  
- No conflicting dependencies (e.g., `runtime_ready` must not be present before this skill's execution).  

**Workflow**  
1. [reuse skill: runtime-installation | when: install_print | provides: runtime_ready]  
2. Execute `install_print` to produce `print_ready`.  
3. Use `inspect` to confirm `print_ready` is in `available_outputs`.  
4. Submit the work order when all requested outputs (e.g., `print_ready`) are present.  

**Verification**  
- Confirm `runtime_ready` is listed in `available_outputs` after `runtime-installation`.  
- Validate `print_ready` is present in `available_outputs` post-installation.  
- Ensure submission succeeds only when both prerequisites are fulfilled.  

**Constraints / Guardrails**  
- Single-use installation: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- Mandatory prerequisite: Failure to install `runtime_ready` before `print_ready` results in voided candidates.  
- No resource constraints: This step consumes 1 work unit for `runtime-installation` and 1 for `install_print`.  

**Output**  
- `runtime_ready`: Confirmed availability in `available_outputs` after `runtime-installation`.  
- `print_ready`: Confirmed availability in `available_outputs` after successful installation.

---
name: runtime-installation-prerequisite
description: |
  Ensures runtime readiness by installing the runtime component
---

### Skill: Runtime Installation Prerequisite  
**Purpose**  
Guarantees `runtime_ready` is available by installing the locked Runtime component, serving as a foundational prerequisite for workflows requiring component installation.  

**When to Use**  
- Before installing any dependent components (export, preview, print, screen, etc.)  
- When `runtime_ready` is not present in `available_outputs`  

**Inputs / Expected Context**  
- `available_outputs` must not include `runtime_ready`  
- Sufficient work units (1 unit consumed for installation)  

**Workflow**  
1. Execute `install_runtime` to produce `runtime_ready`.  
2. Verify `runtime_ready` is in `available_outputs` via `inspect`.  
3. Confirm no irreversible failures (e.g., `candidate_void`) occur during installation.  

**Verification**  
- Confirm `runtime_ready` is listed in `available_outputs` after installation.  
- Ensure no voided candidates due to redundant installations or missing prerequisites.  

**Constraints / Guardrails**  
- Single-use installation: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- Mandatory prerequisite: Failure to install `runtime_ready` before dependent components results in voided candidates.  
- No resource constraints: This step consumes 1 work unit.  

**Output**  
- `runtime_ready`: Confirmed availability in `available_outputs` after successful installation.

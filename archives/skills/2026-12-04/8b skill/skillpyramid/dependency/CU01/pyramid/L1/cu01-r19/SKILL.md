---
name: dependency-cu01-cu01-r19
description: |
  Installs `text_ready` after verifying the mandatory `runtime_ready` prerequisite via a reusable runtime installation step
---

### Provisional Skill: Text Installation Completes with `text_ready`  
**Purpose**  
Installs the `text_ready` component after verifying the mandatory `runtime_ready` prerequisite via a reusable runtime installation step.

**When to Use**  
- When installing `text_ready` as a standalone output.  
- After ensuring `runtime_ready` is available (via `runtime-installation`).  

**Inputs / Expected Context**  
- `starting_stock` must not include `runtime_ready` (supplier-locked).  
- No conflicting dependencies (e.g., `runtime_ready` must not already be in `available_outputs`).  

**Workflow**  
1. [reuse skill: runtime-installation | when: runtime prerequisite | provides: runtime_ready]  
2. Install `text_ready` directly to fulfill the required output.  
3. Submit the work image once `text_ready` is available.  

**Verification**  
- Confirm `runtime_ready` is listed in `available_outputs` after runtime installation.  
- Ensure `text_ready` is available before submission.  

**Constraints / Guardrails**  
- Single-use installation: Reinstalling `runtime` after `runtime_ready` is already present voids the image.  
- Mandatory prerequisite: Failure to install `runtime_ready` first results in voided candidates.  
- No resource constraints: This step consumes 1 work unit.  

**Output**  
- `text_ready`: Confirmed availability in `available_outputs` after successful installation.  
- `runtime_ready`: Confirmed availability via prerequisite installation.

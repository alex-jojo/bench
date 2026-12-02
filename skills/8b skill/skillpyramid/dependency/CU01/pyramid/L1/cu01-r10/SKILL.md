---
name: dependency-cu01-cu01-r10
description: |
  Installs PDF component with runtime readiness verification
---

### Provisional Skill: PDF Installation Prerequisites with Runtime Dependency  
**Purpose**  
Installs the `pdf_ready` component after ensuring runtime readiness through a reusable installation process.

**When to Use**  
- When installing `pdf_ready` and runtime prerequisites must be verified before proceeding.  
- As part of workflows requiring `pdf_ready` with guaranteed runtime foundation.  

**Inputs / Expected Context**  
- `starting_stock` may or may not include `runtime_ready` (supplier-locked, requires explicit installation).  
- No conflicting dependencies (e.g., `runtime_ready` must not already be in `available_outputs`).  

**Workflow**  
1. [reuse skill: runtime-installation | when: runtime_ready missing | provides: runtime_ready]  
2. Execute `install_pdf` to produce `pdf_ready`.  
3. Verify `pdf_ready` is in `available_outputs` via `inspect`.  
4. Ensure no irreversible failures (e.g., `candidate_void`) occur during installation.  

**Verification**  
- Confirm `runtime_ready` is listed in `available_outputs` after installation.  
- Confirm `pdf_ready` is listed in `available_outputs` after installation.  
- Ensure no voided candidates from prerequisite failures.  

**Constraints / Guardrails**  
- **Single-use installation**: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- **Mandatory prerequisite**: Failure to install `runtime_ready` before `pdf_ready` results in voided candidates.  
- **No resource constraints**: This step consumes 1 work unit.  

**Output**  
- `runtime_ready`: Confirmed availability in `available_outputs` after successful installation.  
- `pdf_ready`: Confirmed availability in `available_outputs` after successful installation.

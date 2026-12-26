---
name: dependency-cu04-cu04-r16
description: |
  Provisional Skill: Raster Installation Prerequisites
---

### Provisional Skill: Raster Installation Prerequisites  

**Purpose**  
Delegate Raster component installation prerequisites to the shared dependency chain installation process for sequential validation and execution.  

**When to Use**  
- When preparing to install the Raster component, which requires prerequisite validation.  
- Before attempting `install_raster` to confirm all dependencies are satisfied via the shared process.  

**Inputs / Expected Context**  
- Starting_stock with initial outputs (e.g., `runtime_ready`).  
- Available_outputs list from the work image.  
- Required_output: `raster_ready`.  

**Workflow**  
1. [reuse skill: dependency-chain-installation-process | when: prerequisite validation | provides: sequential component installation with dependency checks]  
2. Attempt `install_raster` only after confirming `raster_ready` via `inspect` (ensured by the shared process).  
3. Submit via `submit_installation` when `raster_ready` is explicitly available (validated by the shared process).  

**Verification**  
- Confirm `episode_completed_operations` includes all prerequisite installations (e.g., `runtime`, `export`) via the shared process before `install_raster`.  
- Ensure `submit_installation` is called only when `raster_ready` is explicitly available, as validated by the shared process.  

**Constraints / Guardrails**  
- Never install `raster` without first delegating prerequisite validation to the shared process.  
- Avoid redundant installations by reusing completed outputs from the shared process.  
- Submit only when `raster_ready` is confirmed by the shared process, not based on partial or unverified prerequisites.  

**Output**  
- A valid work image with `raster_ready` achieved through the shared dependency chain process.  
- No irreversible failures during prerequisite validation or installation sequence.

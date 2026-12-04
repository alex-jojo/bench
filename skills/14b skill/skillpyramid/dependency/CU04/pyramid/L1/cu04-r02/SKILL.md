---
name: dependency-cu04-cu04-r02
description: |
  Provisional Skill: **Install Prerequisites Before Export** (delegates to shared installation process)
---

### Provisional Skill: **Install Prerequisites Before Export**

**Purpose**  
Ensure `export_ready` is installed only after validating dependencies through the shared dependency chain installation process.

**When to Use**  
- When preparing to install `export_ready` and needing to confirm prerequisites are satisfied.  
- When resolving `"missing_processing_prerequisite"` errors for export-related installations.  

**Inputs / Expected Context**  
- Starting_stock with initial outputs (e.g., `runtime_ready`).  
- Available_outputs list from the work image.  
- Required_output: `export_ready`.  

**Workflow**  
1. [reuse skill: dependency-chain-installation-process | when: prerequisite validation needed | provides: sequential installation with dependency checks]  

**Verification**  
- Confirm `episode_completed_operations` includes all prerequisite installations (e.g., `install_runtime`, `install_layout`).  
- Ensure `submit_installation` is called only when `export_ready` is explicitly available (validated by shared process).  

**Constraints / Guardrails**  
- Never install `export_ready` without first validating prerequisites via the shared process.  
- Submit only when `export_ready` is confirmed ready (avoids irreversible failures).  

**Output**  
- A valid work image with `export_ready` ready for submission.  
- No irreversible failures during prerequisite validation or installation sequence.

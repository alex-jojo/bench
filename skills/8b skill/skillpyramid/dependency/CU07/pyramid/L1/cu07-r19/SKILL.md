---
name: dependency-cu07-cu07-r19
description: |
  Installs text components by first establishing runtime readiness and then reusing a shared sequential prerequisite installation sequence to produce text_ready output.
---

### Skill: Text Installation with Sequential Prerequisite Reuse  
**Purpose**  
Installs text components by first establishing runtime readiness and then reusing a shared sequential prerequisite installation sequence to produce text_ready output.

**When to Use**  
Use this skill when installing text components that require a predefined sequence of prerequisite installations. The workflow ensures runtime is installed first, followed by the shared prerequisite sequence, and finally submits when text_ready is available.

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. Install `runtime` to produce `runtime_ready`.  
2. [reuse skill: sequential-prerequisite-installation | when: "install prerequisites" | provides: "sequential component installation"]  
3. Submit when `text_ready` is available.  

**Verification**  
- Confirm `runtime_ready` is installed before invoking the shared sequence.  
- Ensure `text_ready` is available before submission.  

**Constraints / Guardrails**  
- `runtime_ready` must be installed before invoking the shared sequence.  
- The shared sequence must be invoked exactly once and in full.  
- Skipping any step or reordering components voids the image and ends the order.  
- Ensure sufficient work units are available for all installation steps.  

**Output**  
- `text_ready` is produced after completing the shared prerequisite sequence.

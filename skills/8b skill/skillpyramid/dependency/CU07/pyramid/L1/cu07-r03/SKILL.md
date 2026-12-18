---
name: dependency-cu07-cu07-r03
description: |
  Installs font-ready components through sequential prerequisite installation using a shared atomic sequence
---

### Component Installation for Font Readiness  
**Purpose**  
Installs components required for `font_ready` by leveraging a shared prerequisite sequence.  

**When to Use**  
Use this skill when `runtime_ready` is available and `font_ready` is needed as part of a larger workflow.  

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. [reuse skill: sequential-prerequisite-installation | when: runtime_ready | provides: full prerequisite sequence]  
2. Confirm `font_ready` is available as an intermediate output from the shared sequence.  

**Verification**  
- Validate `font_ready` is produced through the shared sequence.  
- Ensure no prerequisites are missing during the sequence.  

**Constraints / Guardrails**  
- The shared sequence must be executed in full; partial execution voids the image.  
- No additional components may be installed outside the shared sequence.  

**Output**  
- `font_ready` as an intermediate output from the sequential prerequisite installation.

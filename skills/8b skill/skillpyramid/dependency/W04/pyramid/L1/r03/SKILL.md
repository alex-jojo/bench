---
name: dependency-w04-r03
description: |
  Provisional Skill: Joint Activation Sequence with Core Preparation
---

### Provisional Skill: Joint Activation Sequence with Core Preparation

**Purpose**  
Execute the core preparation sequence followed by joint activation for work orders requiring `output:activate_joint`.

**When to Use**  
- When `treat_core` and `form_core` are prerequisites for `activate_joint`.  
- When starting stock contains raw core material requiring treatment and formation.  

**Inputs / Expected Context**  
- Starting stock with raw core material (no prior processing).  
- No pre-existing `output:treat_core` or `output:form_core`.  

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: core requires treatment and formation | provides: treated and formed core]  
2. Execute `activate_joint` using the prepared core to produce `output:activate_joint`.  
3. Confirm `output:activate_joint` is available via `inspect` before proceeding.  

**Verification**  
- `inspect` confirms `output:form_core` (from core-preparation-sequence) and `output:activate_joint` are present.  
- `episode_completed_operations` lists `core-preparation-sequence` and `activate_joint` as completed.  

**Constraints / Guardrails**  
- Cannot skip core preparation steps; they are required for `activate_joint` success.  
- Reusing `core-preparation-sequence` avoids redundant core processing.  
- Does not include optional steps like calibration or tuning.  

**Output**  
- `output:activate_joint` as the final product of the sequence, ready for assembly or further processing.

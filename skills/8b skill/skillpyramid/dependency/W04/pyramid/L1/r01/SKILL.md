---
name: dependency-w04-r01
description: |
  Provisional Skill: Direct Treated Core Production with Core Preparation Sequence
---

### Provisional Skill: Direct Treated Core Production with Core Preparation Sequence  
**Purpose**  
Produce a treated core through the core preparation sequence, which includes treatment and formation, as a prerequisite for subsequent joint and assembly operations.

**When to Use**  
- When `treat_core` and `form_core` are required as prerequisites for joint or assembly steps.  
- When the starting stock contains raw core material with no prior processing.

**Inputs / Expected Context**  
- Starting stock with raw core material (no prior processing).  
- No pre-existing `output:treat_core` or `output:form_core`.

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: starting stock has no prior processing | provides: form_core]  
2. Confirm `output:form_core` is available via `inspect` before proceeding to joint or assembly steps.

**Verification**  
- `inspect` confirms `output:form_core` is present in `available_outputs`.  
- `episode_completed_operations` lists both `treat_core` and `form_core` as completed.

**Constraints / Guardrails**  
- Cannot be interrupted or reordered; both steps are required.  
- Reusing this sequence avoids redundant processing in workflows requiring core preparation.  
- Does not include optional steps like calibration or tuning.

**Output**  
- `output:form_core` as the final product of the sequence, ready for use in joint activation, shaping, or assembly.

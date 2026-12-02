---
name: dependency-w04-r12
description: |
  Activate Joint Requires Core Preparation Sequence
---

### Provisional Skill: **Activate Joint Requires Core Preparation Sequence**

**Observed Dependencies:**  
The `activate_joint` tool requires completion of the core preparation sequence (`treat_core → form_core`) as a prerequisite, based on the shared pattern across multiple workflows. This sequence ensures the `form_core` output is available, which fulfills the activation requirement.

**Applicability:**  
This rule applies when the target is to produce `output:activate_joint` after completing the core preparation sequence. The sequence must be executed first to satisfy the prerequisite.

**Inputs / Expected Context**  
- Starting stock with raw core material (no prior processing).  
- No pre-existing `output:treat_core` or `output:form_core`.  

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: activate_joint prerequisite | provides: form_core]  
2. Execute `activate_joint` using the formed core from the sequence.  
3. Confirm availability of `output:activate_joint` via `inspect`.  

**Verification**  
- `inspect` confirms `output:form_core` (from core-preparation-sequence) and `output:activate_joint` are present.  
- `episode_completed_operations` lists `treat_core`, `form_core`, and `activate_joint` as completed.  

**Constraints / Guardrails**  
- Core preparation sequence must complete successfully before `activate_joint`.  
- Cannot skip core preparation; it is a strict prerequisite.  
- Does not include optional steps like calibration or tuning.  

**Output**  
- `output:activate_joint` as the final product, enabled by the core preparation sequence.

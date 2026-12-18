---
name: dependency-r03-r03
description: |
  Expand the period group using the expand-group skill to produce period_expanded.
---

### Expand Period Group
**Purpose**  
Expand the period group using the `expand-group` skill to generate the `period_expanded` output directly.

**When to Use**  
Use this skill when the required output is `period_expanded`, which can be achieved by expanding the period group without intermediate steps.

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet and any required preconditions (e.g., `dictionary_attached` for account expansion).  
- The group to expand is explicitly specified as "period".

**Workflow**  
1. [reuse skill: expand-group | when: expand period group | provides: period_expanded]  
2. Verify `period_expanded` is available in `available_outputs` before proceeding to publication.

**Verification**  
Confirm that `period_expanded` appears in `available_outputs` after the `expand-group` operation is applied.

**Constraints / Guardrails**  
- This skill is specific to period expansion and cannot handle other group types (store/account).  
- The `expand-group` skill must be applied directly; no additional tools or steps are required.  

**Output**  
The `period_expanded` output is available for publication.

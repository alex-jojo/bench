---
name: dependency-r03-r18
description: |
  Skill: Period Expansion Requirement
---

### Skill: Period Expansion Requirement  
**Purpose**  
Ensure period expansion is applied when required by the deliverable.  

**When to Use**  
Use this skill when the target deliverable explicitly requires `period_expanded` as an output.  

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet and any required preconditions (e.g., `dictionary_attached` for account expansion).  
- The group to expand must be specified as `period`.  

**Workflow**  
1. [reuse skill: expand-group | when: period expansion | provides: period_expanded]  

**Verification**  
Check that `period_expanded` appears in `available_outputs` after the expansion tool is applied.  

**Constraints / Guardrails**  
- This skill is narrow and cannot handle multiple group expansions or workflows requiring additional steps (e.g., mapping, indexing).  
- The expansion tool must be applied directly via `expand-group`; reordering or combining with other tools is outside this atomic operation's scope.  

**Output**  
The expanded period output (`period_expanded`) is available for subsequent steps.

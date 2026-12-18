---
name: dependency-r11-r09
description: |
  Skill: Dictionary Attachment for Batch Handoff with Group Expansion Reuse
---

### Skill: Dictionary Attachment for Batch Handoff with Group Expansion Reuse  
**Rule**: When the required output is `dictionary_attached` and the worksheet lacks it, use `load_dictionary` to attach the account dictionary. If group expansion is needed as part of the workflow, reuse `direct-group-expansion` first.  
**Applicability**: Valid when the target deliverable explicitly requires `dictionary_attached` (e.g., "Dictionary handoff" work orders) and the starting_stock does not include it. Also applies when the deliverable requires group expansion after dictionary attachment.  
**Observations**:  
- Trajectory R09 shows `load_dictionary` directly produces `dictionary_attached`, which matches the required output.  
- The step reward increases by 1 after `load_dictionary`, confirming its correctness.  
- Publication succeeds after this step, validating the output meets the deliverable.  

**Unresolved Cases**:  
- If the required output were not `dictionary_attached`, this rule would not apply.  
- If `load_dictionary` were already performed or prerequisites missing, this action would fail (as per tool constraints).  

**Caveat**: This rule is specific to the "Dictionary handoff" task type. Other workflows may require different tools for `dictionary_attached` (e.g., if the dictionary is pre-attached).  

[reuse skill: direct-group-expansion | when: group expansion is needed | provides: expanded group output]

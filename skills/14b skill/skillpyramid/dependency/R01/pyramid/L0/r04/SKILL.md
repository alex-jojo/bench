---
name: dependency-r01-r04
description: |
  Provisional Skill: Dictionary Attachment for Batch Handoff
---

### Provisional Skill: Dictionary Attachment for Batch Handoff

**Supported Rule**:  
When the required deliverable is to attach a dictionary to the worksheet (`dictionary_attached`), and the starting stock lacks this output, the `load_dictionary` tool must be applied before publication. This action is necessary to fulfill the target of the work order, as evidenced by trajectory **R04**, where `load_dictionary` was executed to generate `dictionary_attached` and enable successful publication.

**Applicability**:  
This rule applies when:  
- The work order explicitly requires `dictionary_attached` as a deliverable.  
- The starting stock does not already include `dictionary_attached`.  
- No prior operation (e.g., supplier batch) has already attached the dictionary.  

**Observations from R04**:  
- Initial `available_outputs` included `account_index` and `base_worksheet`, but not `dictionary_attached`.  
- Applying `load_dictionary` added `dictionary_attached` to the worksheet.  
- Publication succeeded only after this output was present.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether alternative workflows (e.g., expanding groups first) could coexist with dictionary attachment. The trajectory does not rule out such steps but shows they were unnecessary here.  
- **Ruled Out**: The need for `map_lines`, `aggregate`, or expansion tools (`expand_account`, etc.) in this specific case, as the deliverable was achieved without them.  

**Unresolved Cases**:  
- Whether `load_dictionary` is universally required for all dictionary-handoff tasks (this instance alone does not generalize).  
- Whether prior supplier operations could have pre-attached the dictionary, avoiding the need for `load_dictionary`.  

**Cited Trajectory**: R04 (successful handoff via `load_dictionary`).

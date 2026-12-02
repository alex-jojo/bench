---
name: dependency-r01-r05
description: |
  Provisional Skill: Reporting-Line Assignment Workflow with Group Expansion Reuse
---

### Provisional Skill: Reporting-Line Assignment Workflow with Group Expansion Reuse  
**Supported Rule**: When the target is to deliver original postings with reporting lines assigned to source accounts, the sequence `load_dictionary → [reuse expand-group-publish | when: account | provides: account_expanded] → map_lines → publish` is valid if the starting_stock includes `base_worksheet`, `period_expanded`, `store_expanded`, and `account_index`. This sequence ensures the required output `mapped_rows` is generated before publication.  

**Applicability**:  
- **Confirmed**: The trajectory (R05) demonstrates that loading the dictionary (`load_dictionary`) and expanding the account via the shared skill (`expand-group-publish`) are prerequisites for `map_lines`, which produces `mapped_rows`. Publishing follows directly once the required output is available.  
- **Unresolved**: The absence of `source_rows` in the initial state (but its presence in step 2) suggests ambiguity about whether `source_rows` is a required input or a byproduct of earlier steps. This could imply alternative workflows if `source_rows` is missing in other contexts.  

**Excluded Possibilities**:  
- The evidence rules out executing `map_lines` before `expand_account` or `load_dictionary`, as the trajectory’s success depends on these steps being completed first.  
- Publishing cannot occur without `mapped_rows`, as seen in the terminal outcome where publication was accepted only after `mapped_rows` was available.  

**Caveat**: This rule is derived from a single successful trajectory and does not account for variations in starting_stock or tool availability in other instances.

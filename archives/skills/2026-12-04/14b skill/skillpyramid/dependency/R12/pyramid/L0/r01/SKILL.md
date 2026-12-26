---
name: dependency-r12-r01
description: |
  Provisional Skill: Expand Account Group for Account Handoff
---

### Provisional Skill: Expand Account Group for Account Handoff

**Supported Rule**:  
If the required output is `account_expanded` and the starting stock includes `base_worksheet`, apply `expand_account` to fulfill the deliverable. This action directly produces the needed output without requiring additional prerequisites, as observed in trajectory **R01** (steps 2–4). The successful publication after `expand_account` confirms that meeting the required output suffices for completion.

**Applicability**:  
This rule applies when the target is to materialize source account codes (as in "Account handoff") and the worksheet lacks `account_expanded`. No prior steps like `load_dictionary` or `index_accounts` were needed in this case, though they might be required in other contexts.

**Unresolved Cases**:  
- **Untested Possibilities**: Whether `expand_account` depends on other outputs (e.g., `dictionary_attached`) in different configurations.  
- **Ruled Out**: The need for `map_lines` or `aggregate` in this specific task, as they were not required to achieve `account_expanded`.  

**Observations**:  
- Trajectory **R01** shows `expand_account` alone sufficed for the deliverable.  
- Inspection confirmed `account_expanded` was available post-processing (step 3).  
- Publication succeeded after fulfilling the required output (step 4).  

**Limitations**:  
A single example cannot confirm this is a universal rule. Alternative explanations (e.g., task-specific dependencies) remain possible.

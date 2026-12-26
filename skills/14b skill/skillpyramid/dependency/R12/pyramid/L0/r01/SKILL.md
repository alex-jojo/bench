---
name: dependency-r12-r01
description: |
  Provisional Skill: Account Expansion for Handoff
---

### Provisional Skill: Account Expansion for Handoff

**Supported Rule**:  
When the required deliverable is `account_expanded` (e.g., "Account handoff" task), use the `expand_account` tool to generate the output. Confirm availability via `inspect` before publishing.  

**Applicability**:  
- **Required Output**: If the work order specifies `account_expanded` as the target, this rule applies.  
- **Prerequisite Check**: Ensure `expand_account` is unvoided and no prior operation has already produced `account_expanded`.  

**Observations from Trajectory R01**:  
- The `expand_account` tool successfully generated `account_expanded` (Step 2).  
- Inspection confirmed the output was available (Step 3).  
- Publication succeeded after meeting the required output (Step 4).  

**Untested Possibilities**:  
- Alternative methods to achieve `account_expanded` (e.g., via `index_accounts` or `load_dictionary`) were not tested in this case.  

**Ruled Out by Evidence**:  
- The task did not require `mapped_rows`, `store_totals`, or other outputs, so steps like `map_lines` or `aggregate` were unnecessary here.  

**Unresolved Cases**:  
- No evidence confirms whether `expand_account` is universally required for all `account_expanded` tasks (e.g., if prerequisites like `dictionary_attached` are missing).  

**Caveat**:  
A single example cannot establish an "always" rule. This skill applies to this instance but may require adaptation if other dependencies (e.g., account dictionaries) are involved.

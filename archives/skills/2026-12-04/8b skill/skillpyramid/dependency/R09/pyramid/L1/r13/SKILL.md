---
name: dependency-r09-r13
description: |
  Ensure dictionary is attached before expanding account group via reusable expand-group skill
---

### Skill: Dictionary-First Account Expansion  
**Rule**: Attach the account dictionary (`load_dictionary`) before expanding the account group using the `expand-group` skill. This ensures prerequisites are met for successful account expansion.  

**Applicability**: Valid when the deliverable requires `account_expanded` and the worksheet lacks `dictionary_attached`. Requires confirmation via `inspect` that the dictionary is not already attached.  

**Workflow**:  
1. Inspect worksheet to confirm `dictionary_attached` is missing  
2. Load dictionary (`load_dictionary`) to attach it  
3. Reuse [reuse skill: expand-group | when: account expansion needed | provides: account_expanded] to expand the account group  

**Verification**: Confirm `account_expanded` appears on the worksheet after execution  

**Constraints**:  
- Must precede any account expansion operations  
- Requires `load_dictionary` to be successfully applied before expansion  
- Cannot be applied if `dictionary_attached` is already present  
- Delegates to `expand-group` for atomic group expansion pattern  

**Output**: `account_expanded` group expansion with dictionary prerequisite satisfied

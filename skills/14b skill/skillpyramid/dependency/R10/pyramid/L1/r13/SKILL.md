---
name: dependency-r10-r13
description: |
  Provisional Skill: Account Group Expansion Dependency
---

### Provisional Skill: Account Group Expansion Dependency

**Supported Rule**:  
Expanding an account group (`expand_account`) requires prior completion of the account index (`account_index`). In trajectory **R13**, attempting `expand_account` immediately after inspecting the worksheet failed, voiding the candidate. This suggests the absence of a prerequisite (e.g., `account_index`) or unresolved dependencies for `expand_account`.

**Applicability**:  
- **Established**: The evidence rules out expanding `account` groups without addressing prerequisites like `index_accounts` or `dictionary_attached`.  
- **Untested Possibility**: The account index might not be strictly required if the `dictionary_attached` (already in starting_stock) implicitly provides necessary mappings.  

**Unresolved Cases**:  
- Whether `index_accounts` or `load_dictionary` must precede `expand_account` is untested here.  
- Alternative paths (e.g., `map_lines` → `aggregate`) may also influence `expand_account` viability.  

**Cited Trajectory**:  
- **R13**: `expand_account` failed after `expand_store` succeeded, indicating group-specific prerequisites.  

**Action Guidance**:  
[reuse skill: inspect-and-validate-prerequisites | when: before executing expand_account | provides: ensures account_index or dictionary_attached is available]  
Prioritize `index_accounts` or verify `dictionary_attached` completeness before attempting `expand_account`. Avoid assuming `expand_account` is independent of other indexing steps.

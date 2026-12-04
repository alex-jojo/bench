---
name: dependency-r09-r14
description: |
  Provisional Skill: Prerequisite for Indexing Accounts
---

### Provisional Skill: Prerequisite for Indexing Accounts

**Observations:**  
In trajectory **R14**, attempting `index_accounts` immediately after `expand_store` caused an irreversible failure (`candidate_void`). The available outputs at that step included `account_index` (from starting_stock) but not `dictionary_attached`. This suggests that `index_accounts` requires the account dictionary to be loaded via `load_dictionary` before execution.

**Supported Rule:**  
- **`load_dictionary` must precede `index_accounts`** to avoid voiding the candidate. The evidence rules out using `index_accounts` without first attaching the dictionary.

**Unresolved Cases:**  
- Alternative explanations (e.g., `account_index` in starting_stock bypassing the need for `load_dictionary`) remain untested. The failure could also stem from incomplete preprocessing, but the trajectory does not confirm this.

**Applicability:**  
This rule applies when `index_accounts` is required and the account dictionary is not already attached. Future tasks should prioritize `load_dictionary` before `index_accounts` to avoid voiding the candidate.  

**Cited Trajectory:**  
- **R14**: `index_accounts` failed after `expand_store` without prior `load_dictionary`.

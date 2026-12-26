---
name: dependency-r07-r04
description: |
  Provisional Skill: **Direct Indexing for Account Handoff**
---

### Provisional Skill: **Direct Indexing for Account Handoff**

**Supported Rule**:  
If the target deliverable is the `account_index` (linking source accounts to supplier keys) and the starting stock includes `base_worksheet` and `dictionary_attached`, then **index_accounts** is the required processing step. Publication succeeds once `account_index` is available.

**Applicability**:  
- Observed in trajectory **R04**:  
  - `index_accounts` produced `account_index` directly (no intermediate steps like `expand_account` or `map_lines` were needed).  
  - Publication succeeded after `account_index` was present, confirming it met the deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: Scenarios where `index_accounts` depends on prior expansions (e.g., `expand_account`) or mappings.  
- **Evidence-Ruled-Out**: No need for `map_lines`, `aggregate`, or expansions in this specific task, as `account_index` was generated directly from the base worksheet and dictionary.  

**Constraints**:  
- This rule applies only when `account_index` is the sole required output and starting stock includes prerequisites.  
- A single example cannot confirm universal applicability; other tasks may require additional steps.  

**Citation**: Trajectory **R04** (steps 2–4: `index_accounts` → `account_index` → `publish`).

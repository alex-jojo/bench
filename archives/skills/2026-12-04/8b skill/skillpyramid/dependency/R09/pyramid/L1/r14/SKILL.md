---
name: dependency-r09-r14
description: |
  Prevent redundant indexing by reusing expand-group for account expansion and conditionally applying index_accounts when account_index is missing
---

### Skill: Prevent Redundant Indexing and Ensure Group Expansion  
**Rule**: Reuse the `expand-group` skill to expand the account group before checking for `account_index`. If `account_index` is present, skip `index_accounts`. Otherwise, proceed.  

**Applicability**: Valid when the workflow requires `index_accounts` but `account_index` may already exist. Requires confirmation via `inspect` that `account_expanded` is available (via `expand-group`) and `account_index` is not present.  

**Workflow**:  
1. [reuse skill: expand-group | when: account group needs expansion | provides: account_expanded]  
2. Inspect `available_outputs` to confirm `account_index` is not present.  
3. If `account_index` is absent, apply `index_accounts` to generate it.  

**Verification**:  
- Confirm `account_expanded` is present after `expand-group` (via `inspect`).  
- Ensure `index_accounts` is only applied when `account_index` is missing.  

**Constraints / Guardrails**:  
- Fails irreversibly if `account_index` is already present (per tool constraints).  
- Requires `expand-group` to be called first to ensure prerequisites for `index_accounts`.  

**Output**:  
- `account_index` if not already present, or no change if it exists.

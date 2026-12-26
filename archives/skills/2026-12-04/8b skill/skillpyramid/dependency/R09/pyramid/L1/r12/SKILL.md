---
name: dependency-r09-r12
description: |
  Provisional Skill: Dictionary Attachment Dependency with Group Expansion
---

### Provisional Skill: Dictionary Attachment Dependency with Group Expansion  
**Rule:** Loading the account dictionary (`load_dictionary`) requires first expanding the account group via `expand-group` and then building the `account_index`.  

**Applicability:** This dependency is triggered when the worksheet lacks the `account_expanded` output, which is required to produce `account_index` before `load_dictionary` can succeed.  

**Workflow:**  
1. [reuse skill: expand-group | when: account group expansion | provides: account_expanded]  
2. `index_accounts` to build the `account_index` from the expanded account data  
3. `load_dictionary` to attach the account dictionary  

**Verification:**  
- Confirm `account_expanded` is present via `inspect` before `index_accounts`  
- Validate `account_index` is produced before attempting `load_dictionary`  

**Constraints / Guardrails:**  
- Must use `expand-group` for account expansion before `index_accounts`  
- Fails if `account_expanded` is missing or `index_accounts` is skipped  
- Does not apply to non-account group expansions (use `expand-group` with appropriate parameters)  

**Output:**  
- `dictionary_attached` after successful `load_dictionary`

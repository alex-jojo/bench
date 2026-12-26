---
name: dependency-r02-r04
description: |
  Provisional Skill: Direct Indexing for Account Handoff
---

### Provisional Skill: Direct Indexing for Account Handoff

**Supported Rule:**  
When the required output is `account_index` and the starting_stock includes `base_worksheet` and `dictionary_attached`, applying `index_accounts` directly completes the task without needing prior expansions (e.g., `expand_account`, `expand_store`, or `map_lines`).  

**Applicability:**  
- Confirmed by trajectory **R04**, where `index_accounts` succeeded immediately after inspection, producing the required `account_index` and enabling publication.  
- No prerequisites (e.g., expanded groups or mapped rows) were required in this case, as the `base_worksheet` and `dictionary_attached` provided sufficient context for indexing.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether prior expansions (e.g., `expand_account`) might be required if the `base_worksheet` lacks explicit account groupings.  
- **Evidence-Ruled-Out Case:** The need for `map_lines` or `aggregate` in this specific task, as they were unused and the deliverable was achieved without them.  

**Alternative Explanations Preserved:**  
- The `base_worksheet` may already contain pre-grouped account data, bypassing the need for expansions.  
- The `dictionary_attached` could implicitly resolve account mappings, avoiding separate indexing steps.  

**Trajectory Reference:**  
- **R04** (steps 2–4): `index_accounts` alone completed the required output, validated by publication success.

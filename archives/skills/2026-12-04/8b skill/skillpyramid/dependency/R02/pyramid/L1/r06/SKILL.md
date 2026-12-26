---
name: dependency-r02-r06
description: |
  Provisional Skill: Reporting-Line Assignment Workflow with Expanded Group Reuse
---

### Provisional Skill: Reporting-Line Assignment Workflow with Expanded Group Reuse  
**Supported Rules:**  
1. **Dictionary Attachment Prerequisite:** `load_dictionary` must precede `index_accounts` to establish the account mapping framework.  
2. **Indexing Before Mapping:** `index_accounts` is required to generate `account_index`, which is a prerequisite for `map_lines` to assign reporting lines to source accounts.  
3. **Final Publication:** Once `mapped_rows` is produced, `publish` must be called immediately to submit the deliverable, as delayed publication risks resource exhaustion or task failure.  

**Applicability:**  
This sequence applies when the target output is `mapped_rows` and the initial worksheet lacks `account_index` or `dictionary_attached`. It assumes the availability of `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Unresolved Cases:**  
- If `account_index` or `dictionary_attached` already exists, this workflow skips those steps.  
- Alternative paths (e.g., using `aggregate` or `expand_*` tools) might be valid if the deliverable requires summarized data or nested groupings.  
- The example does not address scenarios where `map_lines` fails due to missing prerequisites (e.g., unattached dictionary).  

**Citation:** Trajectory R06 demonstrates success with this sequence, confirming its validity for the stated deliverable. However, it does not establish universal rules for all configurations.

## Workflow
1. **Expand Required Group**: [reuse skill: expand-group-to-expanded-output | when: expanded group needed | provides: period_expanded/store_expanded/account_expanded]  
   - If `account_expanded` is required, call `expand_account` to generate it.  
   - If `period_expanded` is required, call `expand_period` to generate it.  
   - If `store_expanded` is required, call `expand_store` to generate it.  
2. **Load Dictionary**: [reuse skill: load_dictionary | when: dictionary not attached | provides: dictionary_attached]  
3. **Index Accounts**: [reuse skill: index_accounts | when: account_index missing | provides: account_index]  
4. **Map Lines**: [reuse skill: map_lines | when: mapped_rows not produced | provides: mapped_rows]  
5. **Publish**: [reuse skill: publish | when: mapped_rows complete | provides: final deliverable]

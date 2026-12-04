---
name: dependency-r11-r13
description: |
  Provisional Skill: **Period Expansion Dependency Check**
---

### Provisional Skill: **Period Expansion Dependency Check**

**Observations from Trajectory R13**  
- Attempting `expand_period` immediately after `expand_account` resulted in a **candidate_void** (terminal failure).  
- The required output `period_expanded` was not achieved, and the order was scrapped.  
- At the time of the failed `expand_period` call, available outputs included `account_expanded`, `base_worksheet`, and `dictionary_attached` (no `mapped_rows` or `account_index`).  

**Established Rules**  
- **Untested possibility**: `expand_period` might succeed if prerequisites like `map_lines` or [reuse skill: apply-index-accounts-tool | when: account indexing | provides: account_index] are completed first.  
- **Evidence rules out**: Directly expanding the period group without addressing account-indexing or mapping dependencies in this configuration.  

**Alternative Explanations**  
- The failure could stem from missing prerequisites (e.g., unprocessed `source_rows` or incomplete account indexing via [reuse skill: apply-index-accounts-tool | when: account indexing | provides: account_index]).  
- The order of operations (e.g., expanding accounts before periods) might not align with hidden dependencies.  

**Applicability**  
This skill applies to work orders requiring `period_expanded` when account-level processing (e.g., [reuse skill: apply-index-accounts-tool | when: account indexing | provides: account_index], `map_lines`) is incomplete. Reordering steps or verifying prerequisites may resolve the issue.  

**Unresolved Cases**  
- Whether `expand_period` could succeed with alternative tool sequences (e.g., `map_lines` → [reuse skill: apply-index-accounts-tool | when: account indexing | provides: account_index] → `expand_period`).  
- If `dictionary_attached` alone suffices for period expansion or if additional data linkage is required.  

**Cited Trajectory**: R13 (Step 4: `expand_period` voided due to missing prerequisites).

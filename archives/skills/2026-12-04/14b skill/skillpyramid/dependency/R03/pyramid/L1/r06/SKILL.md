---
name: dependency-r03-r06
description: |
  Provisional Skill: `map_lines` Dependency Chain for Reporting-Line Assignment
---

### Provisional Skill: `map_lines` Dependency Chain for Reporting-Line Assignment

**Supported Rule:**  
To produce `mapped_rows` (required for publication in this task), the sequence **load_dictionary → [reuse skill: index-accounts | when: account index needed | provides: account_index] → map_lines** must be executed in order. This chain ensures the account dictionary is attached, source accounts are indexed, and original postings are mapped to reporting lines.  

**Applicability:**  
- **Observations from R06:**  
  - `load_dictionary` (step 1) attaches the dictionary, enabling [reuse skill: index-accounts | when: account index needed | provides: account_index] (step 2) to link source accounts to supplier keys.  
  - `map_lines` (step 3) depends on `account_index` (produced by step 2) to assign reporting lines to `source_rows` (from starting_stock).  
  - Publication succeeds only after `mapped_rows` is available.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:**  
  - Using `expand_account`/`expand_period` was unnecessary here because `account_expanded` and `period_expanded` were already in `starting_stock`.  
  - Directly calling `map_lines` without `load_dictionary` or [reuse skill: index-accounts | when: account index needed | provides: account_index] would fail (prerequisites missing).  
- **Untested:**  
  - Whether alternative orders (e.g., [reuse skill: index-accounts | when: account index needed | provides: account_index] before `load_dictionary`) could work if the dictionary were not required for indexing.  
  - If `source_rows` were missing, whether `expand_store` or other expansions would be needed.  

**Limitations:**  
This rule applies only when `account_expanded`, `period_expanded`, and `source_rows` are preloaded. If expansions were missing, `expand_store`/`expand_account` might be required first. Alternative workflows (e.g., using `aggregate` instead of `map_lines`) are not evaluated here.  

**Cited Trajectory:** R06 (task_success: true, steps: load_dictionary → [reuse skill: index-accounts | when: account index needed | provides: account_index] → map_lines → publish).

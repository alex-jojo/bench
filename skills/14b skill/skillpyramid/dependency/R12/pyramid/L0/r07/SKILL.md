---
name: dependency-r12-r07
description: |
  Provisional Skill: Optimize Store Total Generation with Pre-Expanded Groups
---

### Provisional Skill: Optimize Store Total Generation with Pre-Expanded Groups

**Supported Rules:**
- **When** the worksheet already contains `account_expanded`, `period_expanded`, `store_expanded`, and `source_rows` (as in trajectory R07), **then** the required steps to generate `store_totals` are:  
  1. `load_dictionary` (to attach the account dictionary)  
  2. `map_lines` (to assign reporting lines to postings)  
  3. `aggregate` (to compute totals by grouping keys)  
  4. `publish` (once `store_totals` is available).  

- **Prerequisites are validated** by checking `available_outputs` before applying operations. For example, `map_lines` requires `source_rows` and `account_index` (already present in starting_stock).  

- **Redundant expansions** (`expand_account`, `expand_period`, `expand_store`) are **ruled out** if their outputs are already in `starting_stock`, as in R07.  

**Applicability:**  
This sequence applies when the deliverable is `store_totals`, and the worksheet includes all pre-expanded groups and source data. It avoids unnecessary expansions and reuses supplied outputs to minimize calls.  

**Unresolved Cases:**  
- If `account_index` or `source_rows` are missing, `load_dictionary` or `map_lines` might fail, requiring additional steps.  
- Alternative groupings in `aggregate` (e.g., different keys) could alter the required workflow.  

**Evidence:**  
- Trajectory R07 successfully used this sequence with 4 calls (optimal).  
- Observations confirm `store_totals` was generated after `map_lines` and `aggregate`, with no need to re-expand groups.  

**Key Constraint:**  
A failed publication (e.g., missing `store_totals`) would require diagnosing whether `map_lines` or `aggregate` was incomplete, not the expansion steps.

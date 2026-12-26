---
name: dependency-r07-r10
description: |
  Provisional Skill: **Account and Store Expansion Preceding Mapping**
---

### Provisional Skill: **Account and Store Expansion Preceding Mapping**

**Supported Rule:**  
To generate `mapped_rows` (the required deliverable), the sequence **expand_account → index_accounts → expand_store → map_lines** is necessary. This ensures prerequisites for mapping (account indexing and store expansion) are met before assigning reporting lines.

**Applicability:**  
- **Observations from R10:**  
  - `expand_account` and `expand_store` unlocked `source_rows` and `store_expanded`, which were prerequisites for `map_lines`.  
  - `index_accounts` created `account_index`, a dependency for mapping.  
  - Publication succeeded only after `mapped_rows` was produced.  

- **Resource Constraints:**  
  - Starting stock included `period_expanded` and `dictionary_attached`, avoiding redundant steps.  
  - Work units decreased predictably with each irreversible processing step.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `expand_store` could precede `expand_account` (order independence not validated here).  
- **Ruled Out:** Skipping `expand_account` or `index_accounts` (both were required to generate `mapped_rows`).  

**Unresolved Cases:**  
- Variability in starting_stock (e.g., missing `period_expanded`) might require additional expansions.  
- Alternative paths (e.g., using `aggregate` first) were not tested in this trajectory.  

**Trajectory Reference:**  
- **R10** confirmed the necessity of the expansion → indexing → mapping sequence.  
- **Key Observation:** `map_lines` failed if `account_index` or `source_rows` were missing (implied by the step-by-step success).  

**Preserved Alternatives:**  
- If `account_index` is preloaded, `index_accounts` might be skipped.  
- Other group expansions (e.g., `expand_period`) may be optional depending on deliverables.

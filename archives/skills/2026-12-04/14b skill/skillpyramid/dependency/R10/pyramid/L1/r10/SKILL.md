---
name: dependency-r10-r10
description: |
  Provisional Skill for Account Mapping with Reuse Reference
---

### Provisional Skill:  
**When the target is to assign reporting lines to source accounts (required output: `mapped_rows`), and the starting stock includes `base_worksheet`, `store_expanded`, and `dictionary_attached`, the necessary steps are:**  
1. **Expand the account group** (`expand_account`) to unlock `source_rows` (prerequisite for indexing).  
2. [reuse skill: index-accounts-for-account-index | when: account-index needed | provides: account_index]  
3. **Expand the period** (`expand_period`) to unlock period-specific data.  
4. **Map lines** (`map_lines`) to assign reporting lines to postings, producing `mapped_rows`.  
5. **Publish** the worksheet once `mapped_rows` is available.  

---

### Observations & Applicability:  
- **Established dependencies**:  
  - `map_lines` requires `source_rows` (produced by `expand_account`) and `account_index` (produced by `index-accounts-for-account-index`).  
  - `expand_account` must precede indexing to ensure `source_rows` is available.  
  - `dictionary_attached` (in starting stock) enables account indexing without additional steps.  

- **Efficiency**: The trajectory used 5 optimal calls, reusing `store_expanded` and `dictionary_attached` from starting stock. No redundant operations (e.g., `expand_store` or `aggregate`) were needed.  

---

### Untested vs. Ruled-Out Possibilities:  
- **Untested**: Whether `expand_period` could be deferred until after `map_lines` (order independence not confirmed).  
- **Ruled Out**:  
  - `load_dictionary` was unnecessary (dictionary was already attached).  
  - `aggregate` was irrelevant (target was `mapped_rows`, not `store_totals`).  
  - Expanding groups beyond period/account (e.g., `expand_store`) was unnecessary for this deliverable.  

---

### Notes:  
- A single trajectory cannot confirm universal rules (e.g., "always expand account first").  
- Alternative paths (e.g., reordering expansions) remain plausible but untested here.  
- **Trajectory ID**: `R10` (terminal success with `task_success: true`).

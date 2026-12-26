---
name: dependency-r07-r12
description: |
  Provisional Skill: **Account Index Prerequisite**
---

### Provisional Skill: **Account Index Prerequisite**

**Supported Rule:**  
To generate the `account_index` output, the **account dictionary must be attached** (`dictionary_attached`) **before** invoking `index_accounts`. This is evidenced by the failure in trajectory **R12**, where `index_accounts` was called without first using `load_dictionary`, leading to irreversible voiding of the candidate.

**Applicability:**  
- **Required Prerequisite:** `load_dictionary` must precede `index_accounts`.  
- **Context:** The work order targets `account_index`, which depends on the account dictionary for mapping source accounts to supplier keys.  
- **Observations:** In R12, `dictionary_attached` was missing when `index_accounts` was executed, causing failure.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** `index_accounts` can be applied without `dictionary_attached` (e.g., R12 confirms this leads to voiding).  
- **Untested:** Whether `expand_period` or other expansions are required for `index_accounts` (initial stock already included `period_expanded`, so no evidence of necessity).  

**Alternative Explanations:**  
- The failure in R12 might also involve missing `source_rows` or `account_expanded`, but these were present in the available outputs (step 3). The critical missing link was `dictionary_attached`.  

**Trajectory Reference:**  
- **R12** (steps 1–4): `load_dictionary` was not called before `index_accounts`, causing voiding.

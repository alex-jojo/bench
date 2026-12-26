---
name: dependency-r11-r12
description: |
  Provisional Skill: Account Index Dependency
---

### Provisional Skill: Account Index Dependency

**Observations:**  
- In trajectory **R12**, attempting `index_accounts` immediately voided the candidate and ended the order.  
- At the time of failure, the worksheet had `account_expanded` (from starting_stock) but **no evidence of `dictionary_attached`** (the output of `load_dictionary`).  
- The required output `account_index` was never produced, and the task failed despite completing expansions (`store_expanded`, `period_expanded`, `source_rows`).  

**Supported Rule:**  
To execute `index_accounts` successfully, **`load_dictionary` must be performed first** to attach the account dictionary (`dictionary_attached`). This is implied by the irreversible failure when `index_accounts` was called without this prerequisite.  

**Untested Possibility:**  
The failure might also depend on other prerequisites (e.g., `account_expanded` being incomplete or misaligned with the dictionary). However, the evidence **rules out** the possibility that `index_accounts` can proceed without `dictionary_attached`.  

**Alternative Explanations Preserved:**  
- The supplier’s batch might have contained incomplete account data, but this is not confirmed.  
- The `account_expanded` state might require further processing (e.g., mapping) before indexing, but the tool descriptions do not specify this dependency.  

**Applicability:**  
For tasks requiring `account_index`, prioritize `load_dictionary` before `index_accounts`. This aligns with the observed failure in R12 and the tool’s description of `index_accounts` as dependent on supplier record keys.  

**Unresolved Case:**  
Whether `map_lines` or other operations are required before `index_accounts` remains untested in this trajectory.

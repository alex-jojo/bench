---
name: dependency-r03-r10
description: |
  Provisional Skill for Work Order `ledger-r03-training-10`
---

### Provisional Skill for Work Order `ledger-r03-training-10`

**Supported Rule:**  
To deliver *reporting-line detail* (i.e., `mapped_rows`), **expand_account** and **index_accounts** must be completed before **map_lines**, and **expand_period** must be completed to expose `source_rows` as a prerequisite for mapping.  

**Applicability:**  
- **expand_account** and **index_accounts** establish account linkage (via `account_index`) required for mapping.  
- **expand_period** unlocks `source_rows`, which is mandatory for **map_lines** to operate.  
- **map_lines** directly produces the required `mapped_rows` output.  
- **publish** is valid only after `mapped_rows` is available.  

**Observations from Trajectory R10:**  
- `account_expanded` and `account_index` were prerequisites for mapping.  
- `source_rows` became available only after **expand_period** was applied.  
- **map_lines** succeeded only after all dependencies were met.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether **load_dictionary** or **expand_store** could be omitted in other configurations (not required here).  
- **Ruled Out:** Use of **aggregate** or **publish** before `mapped_rows` was generated (would void the candidate).  

**Unresolved Cases:**  
- No evidence confirms whether **index_accounts** depends on **load_dictionary** (dictionary attachment was present but unused).  
- No evidence confirms if **expand_account** and **expand_period** could be reordered without failure.  

**Trajectory Evidence:**  
- Steps 1–5 (R10) confirm the sequence: `expand_account` → `index_accounts` → `expand_period` → `map_lines` → `publish`.  
- Terminal success validates that this sequence meets the deliverable with minimal calls.  

**Alternative Explanations Preserved:**  
- Other paths (e.g., using **aggregate** first) might fail due to missing prerequisites.  
- The role of `dictionary_attached` in this case remains unproven (not used in the successful path).

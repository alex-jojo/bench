---
name: dependency-r01-r06
description: |
  Provisional Skill: **Index, Load, Map, Publish**
---

### Provisional Skill: **Index, Load, Map, Publish**

**Supported Rules:**  
- To deliver `mapped_rows`, **index_accounts** (to link source accounts to supplier keys), **load_dictionary** (to attach the account dictionary), and **map_lines** (to assign reporting lines) must be executed in sequence.  
- **Publish** completes the order once `mapped_rows` is available.  

**Applicability:**  
- This sequence was successful in trajectory **R06** (observed steps: `index_accounts` → `load_dictionary` → `map_lines` → `publish`).  
- The required output `mapped_rows` was achieved without unnecessary steps (e.g., no aggregation or expansions were needed here).  

**Unresolved Cases:**  
- **Untested possibilities:** Could `load_dictionary` precede `index_accounts`? Could `map_lines` skip `load_dictionary` if the dictionary is already attached?  
- **Ruled out by evidence:** No need to expand groups (`expand_account`, `expand_period`, `expand_store`) or aggregate (`aggregate`) in this case, as the required output was achieved directly via mapping.  

**Note:** A single trajectory cannot confirm universal rules. Alternative paths (e.g., reordering steps or skipping `load_dictionary` if redundant) remain plausible but untested here.

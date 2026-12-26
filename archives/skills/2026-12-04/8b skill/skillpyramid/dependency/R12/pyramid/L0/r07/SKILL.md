---
name: dependency-r12-r07
description: |
  Skill: Sequential Processing for Store Totals
---

### Skill: Sequential Processing for Store Totals  
**Rule:** To produce `store_totals`, the sequence **`load_dictionary` → `map_lines` → `aggregate`** is required. This order ensures prerequisites are met:  
1. **`load_dictionary`** attaches the account dictionary (initially missing).  
2. **`map_lines`** generates `mapped_rows` using the dictionary.  
3. **`aggregate`** uses `mapped_rows` to compute `store_totals`.  

**Observations:**  
- The trajectory succeeds by strictly following this sequence, with each step’s output enabling the next (e.g., `dictionary_attached` → `mapped_rows` → `store_totals`).  
- **Ruled out:** Aggregating before mapping (would lack `mapped_rows`).  
- **Unresolved:** If `dictionary_attached` were already present, could `map_lines` be skipped? This case does not test that scenario.  

**Applicability:** Valid for work orders requiring `store_totals` with missing `dictionary_attached` and `mapped_rows`.  
**Limitation:** Single example does not confirm this sequence is universal; other workflows may vary.  

**Cited:** Trajectory `R07` (success via 4 calls) confirms this sequence works.

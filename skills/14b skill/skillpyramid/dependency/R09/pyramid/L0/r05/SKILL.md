---
name: dependency-r09-r05
description: |
  Provisional Skill for Work Order `ledger-r09-training-05`
---

### Provisional Skill for Work Order `ledger-r09-training-05`

**Supported Rule:**  
To deliver `mapped_rows` (reporting-line detail), **load the account dictionary**, **expand the account group** (to expose `source_rows`), and **apply `map_lines`**. Publication succeeds once `mapped_rows` is available.

**Applicability:**  
- **Required Prerequisites:**  
  - `dictionary_attached` (via `load_dictionary`).  
  - `source_rows` (via `expand_account`).  
  - `account_index` (supplied in `starting_stock`).  

- **Sequence:**  
  1. Load the dictionary (`load_dictionary`).  
  2. Expand the account group (`expand_account`) to unlock `source_rows`.  
  3. Map lines (`map_lines`) to produce `mapped_rows`.  
  4. Publish when `mapped_rows` is present.  

**Unresolved Cases:**  
- **Untested Possibility:** If `source_rows` were already present in `starting_stock`, `expand_account` might be unnecessary.  
- **Evidence-Ruled-Out Case:** `expand_account` is required if `source_rows` are missing (as in this trajectory).  

**Observations from Trajectory R05:**  
- `source_rows` became available after `expand_account` was applied.  
- `map_lines` succeeded only after `source_rows` were exposed.  
- Publication was accepted immediately after `mapped_rows` was produced.  

**Alternative Explanations:**  
- If `source_rows` were preloaded (not in `starting_stock`), `expand_account` might not be needed.  
- `load_dictionary` might be optional if the workbook already contains the dictionary, but this case required it.  

**Cited Trajectory:** R05 (terminal task success, 4 optimal calls).

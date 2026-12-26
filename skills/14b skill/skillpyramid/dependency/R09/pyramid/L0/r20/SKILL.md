---
name: dependency-r09-r20
description: |
  Provisional Skill for Work Order `ledger-r09-training-20`
---

### Provisional Skill for Work Order `ledger-r09-training-20`

**Supported Rule:**  
When `source_rows` becomes available (via `expand_account`), **immediately publish** without further processing. The trajectory confirms that `source_rows` was present after **step 3** (expand_account), but publication was delayed until **step 6** (after unnecessary `map_lines` and `aggregate`). The failed publication (`publication_rejected`) suggests the system required `source_rows` to be finalized and published **before** additional steps that overwrite or modify it.

**Applicability:**  
- **Required Output:** The deliverable explicitly demands `source_rows` with period, store, source account, and signed amount.  
- **Critical Timing:** Publishing must occur **after** `source_rows` is fully populated but **before** downstream operations like `map_lines` or `aggregate`, which may alter or depend on it.  

**Evidence from Trajectory R20:**  
- **Step 3** (`expand_account`) produced `source_rows`, but the user proceeded to `map_lines` and `aggregate`, leading to a failed publication.  
- **Observation:** The system rejected the final publication, indicating `source_rows` was not in the correct state at that point (likely overwritten by later steps).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:**  
  - `map_lines` and `aggregate` are **not required** for the deliverable (`source_rows` alone suffices).  
  - Expanding `period` or `store` is **not necessary** when `store_expanded` is already in `starting_stock`.  
- **Untested:**  
  - Whether `source_rows` requires validation (e.g., via `inspect`) before publication.  
  - If `dictionary_attached` (from `load_dictionary`) is a prerequisite for `source_rows` (though the trajectory implies it is not).  

**Alternative Explanations:**  
- The failed publication might stem from a missing prerequisite (e.g., `dictionary_attached` not being used in `source_rows`), but the trajectory does not confirm this.  
- The system might require `source_rows` to be the **only** output present at publication, which was violated by later steps.  

**Actionable Insight:**  
Prioritize publishing **immediately after** `source_rows` is available (via `expand_account`) to avoid overwriting it with downstream operations. Reordering steps to publish earlier would have likely succeeded.

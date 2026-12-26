---
name: dependency-r02-r08
description: |
  Provisional Skill: Expansion Order for Source Rows
---

### Provisional Skill: Expansion Order for Source Rows

**Rule:**  
When the target deliverable requires `source_rows` (original postings with period, store, source account, and signed amount), expanding groups in the sequence **`expand_period` → `expand_store` → `expand_account`** is a valid approach to unlock the required data. This sequence was successful in trajectory **R08**, where `source_rows` became available after all three expansions and enabled publication.

**Applicability:**  
This pattern applies when the worksheet requires exposing nested groups (period, store, account) to reveal `source_rows`. The expansions must be performed in order, as each subsequent expansion depends on the prior one being completed (e.g., `expand_account` likely resolves final mappings to produce `source_rows`).

**Unresolved Cases:**  
- **Untested Possibility:** Could a different expansion order (e.g., `expand_account` first) also yield `source_rows`? The evidence does not rule this out, as the trajectory only demonstrates one valid path.  
- **Alternative Explanation:** The `source_rows` might have been indirectly dependent on the `account_index` or `dictionary_attached` (already present in starting_stock), but the observed steps explicitly required the three expansions.  

**Evidence from R08:**  
- After `expand_period`, `expand_store`, and `expand_account`, `source_rows` appeared in available_outputs.  
- Publication succeeded only after all three expansions, confirming their necessity for the deliverable.  

**Note:** A single example cannot establish an "always" rule. Other trajectories may require different sequences or additional steps (e.g., `map_lines` or `aggregate`).

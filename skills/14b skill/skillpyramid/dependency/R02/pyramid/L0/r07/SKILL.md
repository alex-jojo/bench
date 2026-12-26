---
name: dependency-r02-r07
description: |
  Provisional Skill for Store Close Schedule Delivery
---

### Provisional Skill for Store Close Schedule Delivery

**Supported Rule:**  
To deliver `store_totals` for periods, stores, and reporting lines, **index accounts**, **map lines**, and **aggregate** must be executed in sequence, followed by **publish**. This trajectory confirms that these three processing steps (indexing, mapping, aggregation) are necessary and sufficient when the worksheet already contains expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) and the `dictionary_attached` is present.

**Applicability:**  
- **Required Prerequisites:**  
  - `account_expanded`, `period_expanded`, `store_expanded`, and `dictionary_attached` must be available (as in this trajectory).  
  - `source_rows` must exist to enable `map_lines`.  
- **Ordering:** The sequence `index_accounts → map_lines → aggregate` is valid here, though reordering may be permissible if dependencies are met (e.g., `map_lines` requires `source_rows`, which is already present).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_account`, `expand_period`, or `expand_store` be reapplied if their outputs were missing? (Not ruled out by this trajectory.)  
- **Alternative Explanations:** If `source_rows` were missing, `map_lines` would fail. This trajectory assumes `source_rows` is already present.  

**Evidence from Trajectory R07:**  
- The steps `index_accounts`, `map_lines`, and `aggregate` were required to produce `account_index`, `mapped_rows`, and `store_totals`, which satisfied the deliverable.  
- Publication succeeded only after all three processing steps completed.  
- No expansion tools were needed because their outputs were already in `starting_stock`.  

**Limitation:**  
A single trajectory cannot confirm that this sequence is universally required. Other configurations (e.g., missing expansions, different output names) might necessitate additional steps.

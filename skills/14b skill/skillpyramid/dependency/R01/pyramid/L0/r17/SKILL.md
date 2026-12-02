---
name: dependency-r01-r17
description: |
  Provisional Skill: **Prerequisite Validation for Aggregation**
---

### Provisional Skill: **Prerequisite Validation for Aggregation**

**Observations Established:**  
- The `aggregate` tool requires `mapped_rows` as a prerequisite (attempting `aggregate` without it voids the candidate).  
- `mapped_rows` is produced by `map_lines`, which depends on `source_rows` (available in starting_stock) and likely `account_index` (produced by `index_accounts`, though not explicitly used here).  
- The trajectory failed because `aggregate` was applied prematurely, before `mapped_rows` existed.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled Out:** Aggregation cannot proceed without `mapped_rows` (evidenced by the voided candidate in step 4).  
- **Untested Possibility:** Whether `map_lines` could have been applied earlier (e.g., after `load_dictionary` but before `aggregate`) to generate `mapped_rows` and satisfy the prerequisite.  

**Applicability & Alternatives:**  
- Always validate that `mapped_rows` exists before calling `aggregate`.  
- Alternative paths may involve `index_accounts` or expansions (`expand_account`, `expand_store`) to prepare data for `map_lines`, but these were not tested here.  
- Trajectory **R17** confirms that missing prerequisites (e.g., `mapped_rows`) invalidate `aggregate`, but does not confirm whether `map_lines` alone suffices to generate `mapped_rows`.  

**Unresolved Cases:**  
- Whether `load_dictionary` or `index_accounts` are required before `map_lines` (not tested here).  
- If other expansions (e.g., `expand_period`) are necessary for `map_lines` (not confirmed).  

**Cited Evidence:**  
- Step 4: `aggregate` voided due to missing `mapped_rows` (terminal outcome).  
- Initial missing outputs included `mapped_rows` (required for deliverable).

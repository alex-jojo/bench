---
name: dependency-r09-r07
description: |
  Provisional Skill: Optimal Workflow for Store Close Schedule
---

### Provisional Skill: Optimal Workflow for Store Close Schedule

**Supported Rules:**
- **Load dictionary first** (`load_dictionary`) to attach the account dictionary, enabling subsequent mapping operations. This is required before `map_lines` can assign reporting lines.
- **Map lines next** (`map_lines`) to generate `mapped_rows`, a prerequisite for aggregation.
- **Aggregate directly** (`aggregate`) to produce `store_totals`, the required deliverable. No intermediate expansions (e.g., `expand_store`) are needed if `store_expanded` is already in `starting_stock`.
- **Publish immediately** after aggregation completes, as all required outputs (`store_totals`) are met.

**Applicability:**
- When `starting_stock` includes `account_expanded`, `period_expanded`, `store_expanded`, and `source_rows`, avoid redundant expansions. Reuse these pre-existing outputs to minimize calls.
- The sequence `load_dictionary → map_lines → aggregate → publish` is optimal for this task structure, requiring only 4 calls (matches `minimum_total_calls`).

**Unresolved Cases:**
- **Untested possibility:** If `store_expanded` were missing from `starting_stock`, would `expand_store` be required before aggregation? (Not tested here; evidence rules out this need in this case.)
- **Alternative explanations:** The success here may depend on the supplier’s batch already containing fully expanded groups. If expansions were missing, the workflow might fail at `aggregate` due to missing prerequisites.

**Evidence from Trajectory R07:**
- `load_dictionary` (step 1) attached the dictionary, enabling `map_lines` (step 2).
- `map_lines` generated `mapped_rows`, allowing `aggregate` (step 3) to produce `store_totals`.
- `publish` (step 4) succeeded because all required outputs were met, with no conflicts or voided candidates.

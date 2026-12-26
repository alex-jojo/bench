---
name: dependency-r04-r08
description: |
  Provisional Skill: Expand All Three Groups to Reveal Source Rows
---

### Provisional Skill: Expand All Three Groups to Reveal Source Rows

**Supported Rule**:  
Expanding the `store`, `account`, and `period` groups (via `expand_store`, `expand_account`, `expand_period`) is necessary to make `source_rows` available for publication. In trajectory **R08**, these three expansions were performed sequentially, followed by `publish`, which succeeded because `source_rows` became available after the final expansion of the period group. This suggests that all three expansions are required to unlock the deliverable data.

**Applicability**:  
This rule applies when the target deliverable requires `source_rows` and the initial worksheet lacks them. The expansions likely resolve nested groupings that obscure the source data. The order of expansions in this case (store → account → period) worked, but alternative orders (e.g., period first) may also be valid, as the evidence does not rule them out.

**Unresolved Cases**:  
- **Untested Possibility**: Could fewer than three expansions suffice? (e.g., skipping `expand_account` if the dictionary is already attached).  
- **Evidence-Ruled-Out Case**: Publishing without all three expansions fails, as `source_rows` are not available until the period group is expanded.  

**Observations from R08**:  
- After `expand_store`, `account_expanded` and `store_expanded` were available but not `source_rows`.  
- After `expand_period`, `source_rows` appeared in `available_outputs`, enabling successful publication.  
- No calls to `map_lines` or `aggregate` were needed, as the deliverable did not require transformed or aggregated data.  

**Alternative Explanations**:  
- The `account_index` and `dictionary_attached` in `starting_stock` might have pre-enabled partial expansions, but the trajectory still required all three expansions to unlock `source_rows`.  
- The period expansion may have triggered a cascading reveal of source data tied to time-bound records.  

This skill emphasizes prioritizing group expansions to unlock raw data, reserving mapping/aggregation for deliverables requiring transformed outputs.

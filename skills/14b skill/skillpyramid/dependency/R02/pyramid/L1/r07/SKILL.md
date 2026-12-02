---
name: dependency-r02-r07
description: |
  Provisional Skill: Reuse-Index-Accounts-Map-Aggregate Workflow for Store Totals
---

### Provisional Skill: Reuse-Index-Accounts-Map-Aggregate Workflow for Store Totals

**Supported Rule**:  
When the required deliverable is `store_totals` and the initial worksheet includes `account_expanded`, `period_expanded`, `store_expanded`, and `source_rows`, the sequence **[reuse skill: index-accounts-map-lines | when: mapped_rows needed | provides: indexed accounts and mapped rows]** → `aggregate` is sufficient to produce the deliverable, assuming no prior processing of these steps. This applies when `account_index` and `mapped_rows` are initially missing but `dictionary_attached` is present.

**Applicability**:  
- **Trajectory R07** demonstrates this workflow succeeded with 4 calls (optimal) by reusing the shared indexing/mapping pattern then aggregating totals.  
- Prerequisites: `dictionary_attached` must be present (as in R07’s starting_stock) to enable the reused workflow.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `aggregate` be skipped if prior processing already produced `store_totals`? (Not addressed in R07.)  
- **Evidence-Ruled-Out Case**: Using `expand_account`/`expand_period`/`expand_store` after initial setup is unnecessary if the groups are already expanded (as in R07’s starting_stock).  

**Alternative Explanations**:  
- If `dictionary_attached` were missing, `load_dictionary` would be required before the reused workflow.  
- Other trajectories might reorder steps (e.g., `inspect` first) if resource constraints or dependencies differ.  

**Caveat**: This rule is provisional and derived from a single successful case (R07). It does not guarantee optimal performance in all scenarios with similar structures.

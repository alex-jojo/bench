---
name: dependency-r01-r02
description: |
  Provisional Skill: Store Expansion for Target Output using shared expand-group-publish
---

### Provisional Skill: Store Expansion for Target Output

**Rule:**  
[reuse skill: expand-group-publish | when: store_expanded required | provides: store group expansion and publication]  

**Applicability:**  
This rule applies in scenarios where the worksheet already contains the supplier's batch (`base_worksheet`) and the `account_index` is available. It assumes the `store_expanded` output is explicitly required, and no further grouping (e.g., `period_expanded`) is needed for the deliverable.  

**Observations from Trajectory R02:**  
- The `expand_store` tool produced `store_expanded` (step 3), which was the required output.  
- The `publish` step succeeded after `store_expanded` was available, confirming its sufficiency.  
- The `expand_period` step (step 2) was performed but not strictly necessary for the final deliverable, suggesting it may be an optional preparatory step in some contexts.  

**Unresolved Cases:**  
- **Untested Possibility:** Expanding `period_expanded` or `account_expanded` might be required in other workflows involving additional grouping or mapping (e.g., if `mapped_rows` or `store_totals` were needed).  
- **Evidence Rules Out:** The trajectory confirms that `store_expanded` alone satisfies the "store handoff" task, making further expansions unnecessary in this specific case.  

**Alternative Explanations:**  
- The `expand_period` step could be a redundant action in this instance, but it might be required in workflows involving time-based aggregation (e.g., if `store_totals` were part of the deliverable).  
- The absence of `map_lines` or `load_dictionary` suggests that this trajectory bypassed mapping and dictionary steps, which could be valid if the deliverable does not require reporting lines or account translation.  

**Caveat:**  
A single trajectory cannot establish an "always" or "never" rule. This skill is provisional and should be validated against cases requiring additional grouping or mapping.

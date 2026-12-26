---
name: dependency-r03-r17
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The observations establish that the `aggregate` tool requires the presence of `mapped_rows` to produce `store_totals`. In this trajectory, the attempt to apply `aggregate` failed because `mapped_rows` was not available, as the `map_lines` tool was never called. This rules out the possibility of using `aggregate` independently of `mapped_rows`, though the evidence does not confirm whether `aggregate` could function without it in other contexts.  

**Supported Rule:**  
- **Prerequisite for `aggregate`:** `mapped_rows` must be present to produce `store_totals`.  
  - **Applicability:** The failure of `aggregate` in this case confirms that `mapped_rows` is a required input.  

**Untested Possibility:**  
- Could `aggregate` operate without `mapped_rows` if grouping keys are explicitly defined elsewhere? The evidence does not resolve this, as the trajectory did not test this scenario.  

**Alternative Explanations Preserved:**  
- The failure might also stem from missing grouping keys (e.g., unexpanded `store`, `period`, or `account` groups), though `store_expanded`, `period_expanded`, and `account_expanded` were available.  
- The `aggregate` tool might have failed due to resource constraints (e.g., work units), but the terminal state attributes the failure to a "candidate void," suggesting a logical prerequisite error.  

**Trajectory ID:** R17  
**Observations:**  
- `aggregate` failed with `candidate_void` after `index_accounts` was applied.  
- `mapped_rows` was never generated, preventing `aggregate` from proceeding.

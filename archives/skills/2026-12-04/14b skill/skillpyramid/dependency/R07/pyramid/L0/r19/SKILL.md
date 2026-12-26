---
name: dependency-r07-r19
description: |
  Provisional Skill: **Expand Store Before Indexing Accounts**
---

### Provisional Skill: **Expand Store Before Indexing Accounts**

**Observations Established:**  
- Expanding the store (`expand_store`) is necessary to expose `source_rows`, a prerequisite for operations like `index_accounts` (which produces the required `account_index`).  
- The trajectory failed publication because `account_index` was never generated, despite `expand_store` being performed. This confirms that `expand_store` alone is insufficient for the deliverable.  

**Untested Possibility:**  
- The `index_accounts` tool might need to be applied *after* `expand_store` to generate `account_index`, enabling successful publication. This sequence remains untested in the trajectory.  

**Evidence-Ruled-Out Cases:**  
- Publishing before generating `account_index` (the required output) is invalid. The trajectory’s failed publication confirms this.  
- `expand_store` alone does not fulfill the work order’s target, as it only exposes data, not the indexed account mapping.  

**Alternative Explanations Preserved:**  
- The `load_dictionary` tool might be required for `index_accounts`, but its absence in the trajectory’s `starting_stock` or steps is unresolved.  
- Other group expansions (e.g., `expand_account`) might be redundant or optional for this task.  

**Applicability:**  
This skill applies to work orders requiring an `account_index` deliverable. It assumes `source_rows` must be exposed via `expand_store` before indexing. Unresolved dependencies (e.g., dictionary loading) require further testing.  

**Trajectory ID:** R19.

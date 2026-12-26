---
name: dependency-r07-r15
description: |
  Provisional Skill: Prerequisite Validation for Mapping Operations
---

### Provisional Skill: Prerequisite Validation for Mapping Operations

**Supported Rule:**  
The `map_lines` tool requires the presence of `source_rows` in the worksheet before it can be applied. This is established by the failure in step 4 of trajectory R15, where attempting `map_lines` without `source_rows` caused an irreversible void. The observation confirms that missing prerequisites (like `source_rows`) invalidate processing steps.

**Applicability:**  
Before applying `map_lines`, verify that `source_rows` exists in `available_outputs`. If absent, prioritize expanding a store group (via `expand_store`) to generate `source_rows`, as this is a logical prerequisite for mapping.

**Unresolved Cases:**  
- **Untested Possibility:** The trajectory does not confirm whether `expand_store` would produce `source_rows` (as `store_expanded` was initially missing and untested).  
- **Alternative Path:** The failure does not rule out other ways to obtain `source_rows` (e.g., via supplier batch operations not explicitly described here).  

**Observation Context:**  
In R15, the attempt to call `map_lines` at step 4 failed because `source_rows` was not present, despite `account_index` and `period_expanded` being available. This aligns with the rule that processing steps with missing prerequisites are voided.  

**Actionable Insight:**  
Always inspect `available_outputs` for required prerequisites (e.g., `source_rows` for `map_lines`) before applying tools. If prerequisites are missing, expand relevant groups (e.g., `expand_store`) to fulfill dependencies.

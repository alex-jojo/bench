---
name: dependency-r06-r15
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Mapping Lines Fails When Prerequisites Are Missing or Incorrectly Applied**  

**Observations Establish:**  
- The `map_lines` tool was applied in step 4, but it resulted in a **candidate_void** (irreversible failure), ending the work order.  
- The `map_lines` operation is a prerequisite for producing `mapped_rows`, which is required for aggregation (via `aggregate` → `store_totals`).  
- The failure occurred despite `account_index` (from `index_accounts`) and `dictionary_attached` (from `load_dictionary`) being available, suggesting the issue lies in the `map_lines` step’s parameters or dependencies.  

**Tested vs. Ruled-Out Possibilities:**  
- **Ruled Out:** The `map_lines` tool could not complete its task, preventing the generation of `mapped_rows` needed for `store_totals`.  
- **Untested:** The failure might result from an incorrect mapping logic (e.g., misaligned reporting lines) or missing data, but this remains unverified.  

**Alternative Explanations:**  
- The `map_lines` failure could be due to an invalid input (e.g., unaligned account periods) rather than a tool error.  
- The `aggregate` tool might still produce `store_totals` directly from `account_expanded` and `period_expanded`, but this was not tested in the trajectory.  

**Applicability:**  
- This skill applies to workflows where `map_lines` is a critical step before aggregation, and its failure invalidates downstream outputs like `store_totals`.  
- It highlights the need to verify intermediate steps (e.g., `mapped_rows`) before proceeding to aggregation.  

**Trajectory ID:** R15  
**Key Observation:** `map_lines` failure → `store_totals` not generated.

---
name: dependency-r01-r17
description: |
  Provisional Skill: **Prerequisite Validation for Aggregation**
---

### Provisional Skill: **Prerequisite Validation for Aggregation**

**Supported Rules:**  
- **Aggregation depends on mapped_rows**: The trajectory confirms that attempting `aggregate` before `map_lines` fails (observed in step 4 of R17). The `aggregate` tool requires `mapped_rows` (produced by `map_lines`) as a prerequisite.  
- **Inspect before critical steps**: The initial `inspect` (step 1) revealed available outputs, but the agent proceeded without verifying if `mapped_rows` were present, leading to an invalid `aggregate` call.  

**Applicability:**  
- Always check for `mapped_rows` in available outputs before invoking `aggregate`.  
- Use `map_lines` on `source_rows` (from starting_stock) to generate `mapped_rows` if missing.  

**Unresolved Cases:**  
- **Untested possibility**: Whether `expand_account` or `load_dictionary` indirectly affects `map_lines` prerequisites. The evidence does not rule this out.  
- **Alternative explanation**: If `mapped_rows` were already present in starting_stock (unconfirmed here), `aggregate` could proceed. However, the trajectory explicitly lists `mapped_rows` as initially missing.  

**Cited Trajectory:**  
- R17: `aggregate` failed due to missing `mapped_rows`, confirming the dependency.  

**Key Takeaway:**  
A single failed attempt (R17) establishes that `aggregate` cannot be applied without `mapped_rows`, but does not rule out other workflows involving `expand_*` or `index_accounts` as potential prerequisites for mapping.

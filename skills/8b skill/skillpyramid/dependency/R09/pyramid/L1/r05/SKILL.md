---
name: dependency-r09-r05
description: |
  Provisional Skill: **Reporting-Line Assignment via Mapped Rows with Group Expansion using expand-group**
---

### Provisional Skill: **Reporting-Line Assignment via Mapped Rows with Group Expansion using expand-group**

**Supported Rules:**  
1. **Prerequisite Order:** To produce `mapped_rows`, the sequence `load_dictionary → [reuse skill: expand-group | when: expand account group | provides: account_expanded] → map_lines` must be executed before `publish`.  
   - *Applicability:* Valid for work orders requiring `mapped_rows` as the deliverable, where `starting_stock` includes `account_index` and `period_expanded/store_expanded`.  
   - *Observation:* Trajectory R05 successfully achieves `mapped_rows` only after `load_dictionary` (step 1), the expanded account group (step 2), and `map_lines` (step 3).  

2. **Single-Use Constraints:** Once `map_lines` is applied, reusing it or other tools (e.g., `aggregate`) voids the candidate (as seen in the irreversible failure rule).  
   - *Applicability:* Critical for avoiding redundant steps in resource-constrained scenarios (e.g., limited `work_units`).  

**Unresolved Cases:**  
- **Alternative Paths:** Could `expand_period` or `expand_store` replace `expand_account` in some contexts? The evidence rules this out for this instance, as the expanded account group was explicitly required (step 2).  
- **Dictionary Dependency:** If `dictionary_attached` is already present (e.g., from prior steps), `load_dictionary` might be skipped. However, this trajectory assumes it is initially missing.  

**Caveats:**  
- This skill applies to the specific case where `mapped_rows` is the target and `account_index` is part of `starting_stock`.  
- A failed publication (e.g., missing `mapped_rows`) could result from omitting the expanded account group or `map_lines`, as seen in the irreversible failure rule.  

**Cited Evidence:**  
- Trajectory R05 (ID: R05) demonstrates the successful sequence of steps leading to `mapped_rows` and publication.  
- Observations confirm that `load_dictionary` and the expanded account group are prerequisites for `map_lines` in this context.

---
name: dependency-r01-r20
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The required output `source_rows` must be explicitly generated or available in the worksheet for publication to succeed. The trajectory's failure to produce `source_rows` (despite generating `mapped_rows` and `store_totals`) rules out the possibility that `mapped_rows` or aggregated totals alone suffice for the deliverable.  

**Observations:**  
- **Tested Rule:** `map_lines` produces `mapped_rows`, but the target requires `source_rows`.  
- **Ruled Out:** `mapped_rows` cannot replace `source_rows` as the deliverable.  
- **Untested Possibility:** Could `source_rows` be derived from `base_worksheet` without explicit processing (e.g., via `map_lines` or `aggregate`)? The trajectory’s failure suggests this is unverified.  

**Applicability:**  
- **Always:** Publication requires `source_rows` to be present.  
- **Never:** `mapped_rows` or aggregated totals alone meet the deliverable’s requirements.  

**Unresolved Case:**  
The trajectory’s steps did not generate `source_rows`, leaving open whether `base_worksheet` contains implicit `source_rows` or if additional tools (e.g., `index_accounts`) could unlock it.  

**Citations:**  
- Trajectory ID: `R20`  
- Observation: Publication rejected due to missing `source_rows` (step 6).  
- Available outputs after step 5: `store_totals` and `mapped_rows` but not `source_rows`.

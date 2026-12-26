---
name: dependency-r05-r08
description: |
  Provisional Skill: Expand Account, Period, and Store Groups to Generate Source Rows
---

### Provisional Skill: Expand Account, Period, and Store Groups to Generate Source Rows

**Supported Rule**:  
Expanding the account, period, and store groups in sequence (via `expand_account`, `expand_period`, `expand_store`) generates the required `source_rows` output, enabling publication without additional processing steps. This was confirmed in trajectory **R08**, where these expansions produced `source_rows` directly, allowing immediate publication.

**Applicability**:  
This rule applies when the deliverable requires `source_rows` with period, store, source account, and signed amount details. The trajectory shows that expanding these groups unlocks the necessary data structure for the worksheet to meet the target.

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_store` alone suffice if the worksheet already contains period and account data? (Not tested here.)  
- **Evidence-Ruled-Out**: Use of `map_lines` or `aggregate` is unnecessary in this case, as `source_rows` were available post-expansion without mapping or aggregation.  

**Observations from R08**:  
- After `expand_store`, `source_rows` appeared in `available_outputs`, fulfilling the deliverable.  
- Publication succeeded without invoking `map_lines` or `aggregate`, confirming that expansion alone met requirements.  

**Limitation**:  
A single example cannot establish an "always" rule. Alternative explanations (e.g., pre-existing data in `base_worksheet`) remain possible but unverified.

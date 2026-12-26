---
name: dependency-r07-r17
description: |
  Provisional Skill: Aggregation Dependency on Mapping
---

### Provisional Skill: Aggregation Dependency on Mapping

**Supported Rule**:  
Aggregation (`aggregate`) requires `mapped_rows` to be present as a prerequisite. Attempting to aggregate without first producing `mapped_rows` via `map_lines` voids the candidate and ends the order.  

**Applicability**:  
- Observed in trajectory **R17**: The `aggregate` step failed because `mapped_rows` were not available (only `account_index` was present). This aligns with the rule that aggregation depends on prior mapping.  
- The work order’s required output (`mapped_rows`) was never completed, as `map_lines` was not executed.  

**Unresolved Cases**:  
- Whether `index_accounts` must precede `map_lines` (not tested here; the trajectory did not attempt `map_lines`).  
- Whether `aggregate` is ever required for the deliverable (the target was `mapped_rows`, not `store_totals`).  

**Alternative Explanations**:  
- The failure might have been avoided by executing `map_lines` first to produce `mapped_rows`, then publishing directly without aggregation.  

**Cited Evidence**:  
- Trajectory **R17** step 4: `aggregate` caused a void due to missing `mapped_rows`.  
- Initial missing outputs included `mapped_rows`, indicating it was not yet produced.  

**Note**: A single example cannot confirm that aggregation *always* requires mapping or that mapping *never* requires indexing. Further testing is needed.

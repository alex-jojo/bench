---
name: dependency-r04-r20
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Observations establish that the required output `source_rows` was not achieved** in trajectory `R20`, despite the use of `map_lines` (producing `mapped_rows`) and `aggregate` (producing `store_totals`). The terminal `publication_rejected` indicates the worksheet did not meet the deliverable criteria.  

**Tested possibility**:  
The evidence rules out using `aggregate` to produce `store_totals` as the final output, as the target requires `source_rows` (original postings with period, store, account, and amount).  

**Untested possibility**:  
The untested possibility is whether `map_lines` alone (without aggregation) could produce `source_rows` directly, but this remains unresolved due to the rejected publication. Alternative explanations include incomplete mapping or missing prerequisites for `source_rows`.  

**Key rule**:  
`aggregate` is invalid for this task if the deliverable requires `source_rows` rather than aggregated `store_totals`.  

**Trajectory ID**: R20  
**Applicability**: This rule applies to workflows where the target output is unmodified original data (`source_rows`) rather than aggregated totals.

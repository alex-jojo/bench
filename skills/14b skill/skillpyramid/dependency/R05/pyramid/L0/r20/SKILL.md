---
name: dependency-r05-r20
description: |
  Provisional Skill: Expand Store Group to Enable Source Rows
---

### Provisional Skill: Expand Store Group to Enable Source Rows

**Observations & Applicability**  
- **Established Rule**: The `expand_store` operation is required to generate `source_rows` (observed in trajectory R20, step 3). Without this, the deliverable's core requirement ("one original posting per row") cannot be fulfilled.  
- **Dependency Chain**: `expand_store` → `source_rows` → `map_lines` (produces `mapped_rows`) → `aggregate` (produces `store_totals`). These steps were executed in R20 but failed publication, suggesting additional prerequisites may be unmet (e.g., incomplete mapping or missing dictionary linkage).  

**Untested Possibility vs. Ruled-Out Cases**  
- **Ruled Out**: Expanding `store` alone is insufficient for publication (R20 failed despite `source_rows`, `mapped_rows`, and `store_totals` being present).  
- **Untested**: Whether `load_dictionary` (executed in R20) must precede `map_lines` to ensure accurate reporting line assignments.  

**Alternative Explanations**  
- The publication failure in R20 may stem from incomplete data linkage (e.g., `account_index` not fully utilized) or an unmet deliverable criterion (e.g., missing `period` data). Further testing is needed to confirm if `expand_period` or `index_accounts` are also required for publication.  

**Trajectory Reference**  
- R20: `expand_store` enabled `source_rows`, but publication failed despite completing `map_lines` and `aggregate`.  

**Preserved Ambiguity**  
- The minimal call count (3) vs. actual calls (6) in R20 suggests redundant steps (e.g., `load_dictionary` and `inspect`) may not be strictly necessary, but this requires validation.

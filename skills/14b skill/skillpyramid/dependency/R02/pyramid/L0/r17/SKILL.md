---
name: dependency-r02-r17
description: |
  Provisional Skill: Mapping Precedence for Reporting-Line Assignment
---

### Provisional Skill: Mapping Precedence for Reporting-Line Assignment

**Supported Rule**:  
To deliver `mapped_rows` (reporting-line detail), **index accounts** first (`index_accounts`) to create an account index, then **map lines** (`map_lines`) to assign reporting lines. Aggregation (`aggregate`) is unnecessary unless `store_totals` is explicitly required.

**Applicability**:  
- Observed in trajectory **R17**:  
  - `index_accounts` was correctly applied first (Step 2), producing `account_index`.  
  - However, `map_lines` (required to generate `mapped_rows`) was **never executed**.  
  - Instead, `aggregate` was called (Step 4), which failed because:  
    - `aggregate` requires `mapped_rows` as input (via `map_lines`), but this prerequisite was unmet.  
    - The operation voided the candidate, ending the order prematurely.  

**Untested Possibility**:  
- Whether `load_dictionary` or `expand_*` operations (e.g., `expand_store`) were needed to prepare data for `map_lines`. These were not tested in R17.  

**Evidence-Ruled-Out Cases**:  
- Using `aggregate` before `map_lines` is invalid for this task. The attempt in R17 confirmed this: applying `aggregate` without `mapped_rows` voided the candidate.  

**Alternative Explanations**:  
- The trajectory might have prioritized aggregation mistakenly, assuming `mapped_rows` was already present. However, the starting_stock explicitly listed `source_rows`, not `mapped_rows`, confirming the need for `map_lines`.  

**Actionable Insight**:  
Always verify that `map_lines` is executed **before** any aggregation steps when `mapped_rows` is the target deliverable.

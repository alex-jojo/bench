---
name: dependency-r08-r01
description: |
  Provisional Skill: Period Expansion for Handoff
---

### Provisional Skill: Period Expansion for Handoff

**Supported Rule**:  
When the required deliverable is `period_expanded` (e.g., "Period handoff"), **expanding the period group** using the `expand_period` tool directly fulfills the target. This is evidenced by trajectory **R01**, where applying `expand_period` added `period_expanded` to available outputs, enabling successful publication without further steps.

**Applicability**:  
This rule applies when:  
- The work order explicitly requires `period_expanded` as the output.  
- The base worksheet is already present (as in `starting_stock`).  
- No prior processing (e.g., `map_lines`, `aggregate`) is required to generate intermediate data.  

**Unresolved Cases**:  
- **Untested possibilities**: Trajectory R01 does not confirm whether other operations (e.g., `expand_account`, `load_dictionary`) might also produce `period_expanded` indirectly.  
- **Evidence rules out**: The need for `map_lines` or `aggregate` in this specific case, as their outputs (`mapped_rows`, `store_totals`) were not required for publication.  

**Caveat**:  
A single example cannot establish an "always" rule. This skill is provisional and context-dependent. For instance, if the worksheet required grouping by `store` or `account`, `expand_store` or `expand_account` might be necessary instead.  

**Trajectory Reference**:  
- **R01**: `expand_period` succeeded with 1 call, meeting the target `period_expanded` and allowing publication.

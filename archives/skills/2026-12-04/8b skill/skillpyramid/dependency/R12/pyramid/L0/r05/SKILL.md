---
name: dependency-r12-r05
description: |
  Provisional Skill: Mapping Lines for Reporting-Line Assignment
---

### Provisional Skill: Mapping Lines for Reporting-Line Assignment  
**Supported Rule**: When `account_index` is available and the target deliverable requires assigning reporting lines to original postings (e.g., `mapped_rows`), use the `map_lines` tool directly. This bypasses the need for intermediate expansions (e.g., `period_expanded`) if the required outputs (`mapped_rows`) are already derivable from existing groups.  

**Applicability**:  
- **Valid in this case**: The trajectory successfully used `map_lines` after `load_dictionary` and `expand_period`, producing `mapped_rows` without requiring additional expansions.  
- **Untested possibilities**: Expanding other groups (e.g., `store_expanded`, `account_expanded`) might also enable `map_lines`, but this example does not confirm or refute their necessity.  

**Evidence Rules Out**:  
- Applying `map_lines` without `account_index` (a prerequisite) would fail, as seen in the terminal feedback (e.g., `irreversible_failure` for missing prerequisites).  

**Unresolved Cases**:  
- The example does not test whether `expand_period` is strictly required for `map_lines` to succeed. Alternative workflows (e.g., skipping `expand_period`) may or may not work, but this trajectory does not validate or invalidate them.  

**Caveat**: This rule is specific to the observed case and cannot generalize to all scenarios. Other configurations may require additional steps (e.g., expansions) to satisfy dependencies.  

**Cited Trajectory**: `R05` demonstrates that `map_lines` can produce `mapped_rows` when `account_index` is present, aligning with the required deliverable.

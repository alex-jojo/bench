---
name: dependency-r12-r03
description: |
  Provisional Skill: Period Expansion for Key Materialization
---

### Provisional Skill: Period Expansion for Key Materialization

**Supported Rule**:  
When the deliverable requires materializing the *period key* (i.e., `period_expanded` as the required output), the `expand_period` tool must be applied to open the exposed period group. This action directly produces the necessary `period_expanded` output, enabling successful publication.

**Applicability**:  
This rule applies to work orders where the target explicitly demands the period key be materialized on records, as seen in trajectory **R03**. The step `expand_period` was critical to fulfilling the `period_expanded` requirement, which was confirmed by the terminal `task_success`.

**Unresolved Cases**:  
- **Untested Possibility**: Could other expansions (e.g., `expand_account` or `expand_store`) be omitted if the worksheet already contains sufficient period data? The evidence does not rule this out.  
- **Evidence-Ruled-Out Case**: The trajectory confirms that `expand_period` is necessary when `period_expanded` is required. Skipping it would leave the required output unmet, as observed in the initial missing outputs (`period_expanded` was explicitly listed as missing).

**Alternative Explanations**:  
- The order of expansions (`expand_account` → `expand_store` → `expand_period`) may not be strictly necessary, but the trajectory shows this sequence worked. Other sequences (e.g., `expand_period` first) might also succeed but were not tested here.  
- The `source_rows` appearing post-`expand_period` suggests period expansion might unlock data dependencies, but this is speculative without further evidence.  

**Cited Trajectory**:  
- **R03**: `expand_period` was the third step, producing `period_expanded` and enabling publication. The terminal outcome confirmed `task_success` with `correct_submission`.  

This skill emphasizes the necessity of `expand_period` for period key materialization but preserves ambiguity about redundant steps or alternative sequences.

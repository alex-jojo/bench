---
name: dependency-r05-r08
description: |
  Provisional Skill: Store Expansion for Source Rows
---

### Provisional Skill: Store Expansion for Source Rows

**Observed Rule**:  
When the required deliverable is `source_rows`, expanding the store group (`expand_store`) is a valid step that generates the necessary output. In trajectory **R08**, this action was followed by the appearance of `source_rows` in available outputs, enabling successful publication.

**Applicability**:  
This applies when `source_rows` is explicitly required, and the worksheet lacks it initially (as in R08's `initially_missing_outputs`). The expansion of store groups appears critical for unlocking source-level data in this context.

**Unresolved Cases**:  
- **Untested Possibilities**: Could `source_rows` also be generated via alternative paths (e.g., combining `expand_account` + `expand_period`)? This trajectory does not test such combinations.  
- **Evidence-Ruled-Out Cases**: Expanding account (`expand_account`) or period (`expand_period`) alone did not produce `source_rows` in R08, suggesting these steps are insufficient for this deliverable. However, they may still be necessary for other outputs (e.g., `account_expanded` or `period_expanded`).  

**Alternative Explanations**:  
The supplier’s batch might precompute `source_rows` under certain conditions, but R08’s initial state explicitly listed `source_rows` as missing, requiring active processing.  

**Caveat**:  
This rule is provisional. A single trajectory cannot confirm that `expand_store` is *always* required for `source_rows` or that other steps are *never* relevant. Further testing is needed to validate broader dependencies.

---
name: dependency-r07-r20
description: |
  Provisional Skill: Store Expansion for Source Rows
---

### Provisional Skill: Store Expansion for Source Rows

**Supported Rule**:  
Expanding the store group (`expand_store`) is necessary to generate the required `source_rows` output for the deliverable. Observations from trajectory **R20** confirm that `source_rows` becomes available immediately after `expand_store` is executed (step 3), indicating this operation is a prerequisite for fulfilling the task.

**Applicability**:  
This rule applies when the deliverable explicitly requires `source_rows` and the worksheet lacks this output initially. The trajectory shows that `expand_store` is required to unlock `source_rows`, which aligns with the task’s goal of delivering one original posting per row.

**Unresolved Cases**:  
- **Untested Possibility**: Publishing after `expand_store` (step 3) might have succeeded, as `source_rows` was available at that point. The trajectory instead proceeded with unnecessary steps (`map_lines`, `aggregate`), which may have masked a valid submission path.  
- **Evidence-Ruled-Out Case**: The current path (including extra steps) is suboptimal. The terminal outcome shows the task failed despite completing `source_rows` and other steps, suggesting that **additional processing beyond `expand_store` may not be required** for publication. However, this remains unconfirmed due to the failed submission.

**Alternative Explanations**:  
The failure to publish could stem from missing prerequisites (e.g., incomplete indexing or dictionary attachment) or from the system rejecting `source_rows` as insufficient for the deliverable. The trajectory does not clarify whether `source_rows` alone meets the target or if further mapping/aggregation is mandatory. Future tasks should test whether publishing after `expand_store` alone achieves success.

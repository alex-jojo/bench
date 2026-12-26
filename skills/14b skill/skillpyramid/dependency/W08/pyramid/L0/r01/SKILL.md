---
name: dependency-w08-r01
description: |
  Provisional Skill: Direct Core Treatment for Treated Core Output
---

### Provisional Skill: Direct Core Treatment for Treated Core Output

**Supported Rule**:  
When the target is `output:treat_core` and the starting stock contains no prior processing (as indicated by empty `available_outputs` and `episode_completed_operations`), the `treat_core` operation alone suffices to meet the deliverable. This is confirmed by the trajectory where `treat_core` was executed directly, producing the required output without intermediate steps like `form_core`.

**Applicability**:  
This rule applies to scenarios where the workpiece is in its raw state (no prior processing) and the goal is solely the treated core. The example demonstrates that no calibration, assembly, or tuning steps are required for this specific target.

**Unresolved Cases**:  
- **Untested Possibility**: Whether `form_core` is a prerequisite for `treat_core` in other contexts (e.g., if starting stock requires shaping or forming first). The evidence here does not rule this out, as the trajectory did not attempt `form_core`.  
- **Evidence-Ruled-Out Case**: Repeating `treat_core` after scrapping the workpiece (e.g., due to failed prior steps) is invalid, as per the instruction that repeating a completed operation scraps the workpiece.  

**Alternative Explanations**:  
The trajectory does not confirm whether `form_core` could also be used to achieve `output:treat_core` (e.g., via a different processing chain). This remains an open possibility unless explicitly tested.  

**Preserved Dependencies**:  
- `inspect` is required to confirm available outputs and completed operations before submission.  
- `finish_work_order` is the correct submission tool for local targets like `output:treat_core`.  

This skill emphasizes minimal steps for raw-to-treated-core workflows but avoids generalizing beyond the observed conditions.

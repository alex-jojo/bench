---
name: dependency-w12-r01
description: |
  Provisional Skill: Reuse Core Treatment via Shared Atomic Operation
---

### Provisional Skill: Reuse Core Treatment via Shared Atomic Operation

**Observed Rule**:  
This workflow delegates core treatment to the `core-treatment-activation-validation` skill, which handles the atomic `treat_core` operation as a prerequisite. The trajectory confirms:  
1. Initial inspection showed no outputs.  
2. Reused `[reuse skill: core-treatment-activation-validation | when: core treatment | provides: output:treat_core]` to produce `output:treat_core`.  
3. Subsequent inspection confirmed the output, and submission succeeded.  

**Applicability**:  
Applies when the target is `output:treat_core` and the starting stock is unprocessed. The shared skill ensures prerequisite validation and core treatment without requiring intermediate steps like `form_core` (which may be optional in this context).  

**Unresolved Cases**:  
- **Untested Possibility**: If `form_core` is implicitly required by `treat_core`, this reuse might fail. However, the original trajectory succeeded without it.  

**Preserved Dependencies**:  
- Core treatment is now delegated to the shared atomic skill.  
- Submission logic remains unchanged.  

**Future Guidance**:  
Test whether `form_core` is a hidden prerequisite by attempting to reuse this skill on a stock explicitly lacking a formed core.  

## Workflow
1. [reuse skill: core-treatment-activation-validation | when: core treatment | provides: output:treat_core]  
2. Use `finish_work_order` to submit `output:treat_core`  

## Verification
- Confirm `output:treat_core` availability via inspection  
- Ensure no processing errors during reuse of shared skill  

## Constraints / Guardrails
- Reusing the shared skill is single-use; repeating operations scraps the workpiece  
- Prerequisite validation (implicit in shared skill) ensures compatibility with downstream operations if needed

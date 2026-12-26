---
name: dependency-w12-r02
description: |
  Provisional Skill: Form Core Output Production with Reused Prerequisites
---

### Provisional Skill: Form Core Output Production with Reused Prerequisites

**Supported Rule**:  
To produce the *formed core output* (`output:form_core`), first reuse the `core-treatment-activation-validation` skill to ensure prerequisite processing (including `treat_core`), then execute the `form_core` processing step. This is confirmed by the trajectory where the target required `output:form_core`, and running `form_core` directly generated the needed output after inspection validated its availability.

**Applicability**:  
- **Observed Conditions**: The starting stock included no prior outputs, but the target required `output:form_core`. The `core-treatment-activation-validation` skill was reused to ensure `output:treat_core` availability, followed by successful execution of `form_core`.  
- **Resource Context**: The operation consumed 1 work unit for `form_core` and succeeded without requiring prior steps (e.g., `treat_core` was guaranteed via reuse).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `form_core` be skipped if `output:form_core` was already present in starting_stock? (Not addressed here; this instance assumes it was absent.)  
- **Alternative Pathways**: Are there scenarios where `form_core` is unnecessary (e.g., if the target were a derivative product requiring `form_core` as input)? The evidence does not rule this out.  

**Constraints**:  
- A single example (this trajectory) does not establish that `form_core` is *always* required for `output:form_core` or that it is *never* redundant.  
- The `core-treatment-activation-validation` skill must be completed before `form_core` execution.  

**Preserved Explanations**:  
- The trajectory does not confirm whether `form_core` depends on other steps beyond `treat_core` (e.g., calibration).  
- The success of `finish_work_order` after `form_core` confirms the acceptance rule for this target but does not validate broader dependencies.

## Workflow
1. [reuse skill: core-treatment-activation-validation | when: prerequisite validation | provides: output:treat_core]
2. Execute `form_core` processing to produce `output:form_core`

## Verification
- Confirm availability of `output:form_core` post-processing
- Ensure no processing errors or workpiece scrapping during execution
- Validate that `core-treatment-activation-validation` completed successfully before `form_core` execution

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- `core-treatment-activation-validation` must be completed before `form_core` execution
- Prerequisite validation via reused skill ensures `output:treat_core` availability for downstream operations

## Output
- `output:form_core` (core-forming station output)

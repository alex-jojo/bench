---
name: dependency-w03-r11
description: |
  Provisional Skill: Core Treatment as a Prerequisite for Core Formation
---

### Provisional Skill: Core Treatment as a Prerequisite for Core Formation  
**Supported Rule**: The `form_core` tool requires the `treat_core` output as a prerequisite.  
**Applicability**: This rule applies when the target is to produce the `output:form_core`, and the `output:treat_core` has not been generated prior to attempting `form_core`.  
**Observed Evidence**:  
- The trajectory attempted `form_core` (step 4) but failed with a `missing_processing_prerequisite` error, indicating a dependency gap.  
- Prior steps completed `shape_joint`, `calibrate_bench`, and `tune_unit`, but `treat_core` was not executed.  
- The starting stock explicitly states that "all other listed processing has not been performed," implying `treat_core` was unaddressed.  
**Untested Possibility**:  
- The `form_core` tool might require additional prerequisites beyond `treat_core` (e.g., `assemble_unit` or `package_unit`), but the evidence rules out the possibility that `treat_core` is not required.  
**Alternative Explanations**:  
- The failure could stem from unobserved dependencies (e.g., resource exhaustion or tool-specific constraints), but the trajectory’s failure mode directly links to the absence of `treat_core`.  
**Resolution**: Ensure `treat_core` is completed before invoking `form_core` to avoid premature termination.

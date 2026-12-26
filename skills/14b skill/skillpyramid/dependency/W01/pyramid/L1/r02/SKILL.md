---
name: dependency-w01-r02
description: |
  Provisional Skill: Form Core Output When Treated Core Is Present
---

### Provisional Skill: Form Core Output When Treated Core Is Present

**Observed Rule**:  
If the target is to produce `output:form_core` and `output:treat_core` is already present in the starting stock, then running the `form_core` tool is required to generate the needed `output:form_core`. Inspection confirms availability after processing.

**Applicability**:  
- **Supported**: The trajectory confirms that `form_core` must be executed when `treat_core` is present but `form_core` is missing. This aligns with the goal of producing `output:form_core` and the tool's requirement to generate it.  
- **Unresolved**: Whether `treat_core` is a prerequisite for `form_core` (as implied by the starting stock) or if `form_core` could be generated independently in other contexts (e.g., if `treat_core` were not present). This case does not test scenarios where `treat_core` is absent.

**Untested Possibility vs. Ruled-Out Cases**:  
- **Untested**: Whether `form_core` could be produced without `treat_core` (e.g., if `treat_core` were not in starting stock).  
- **Ruled Out**: The trajectory confirms that `treat_core` alone is insufficient for submission; the target `output:form_core` must be explicitly generated via `form_core` processing.  

**Alternative Explanations**:  
The presence of `treat_core` in starting stock may indicate a prior step (e.g., `treat_core` was completed in a prior work order). However, the rules do not clarify whether `treat_core` is a dependency for `form_core` or merely coincidental in this case. Further evidence is needed to confirm dependencies beyond this instance.

## Workflow
1. [reuse skill: direct-tool-execution | when: target is output:form_core and no prerequisites are required | provides: execute form_core directly]
2. Confirm output availability via inspection
3. Submit via finish_work_order when the target output is achieved

## Verification
- Output is available in available_outputs after tool execution
- No missing_processing_prerequisite errors during execution

## Constraints / Guardrails
- Only applicable for tools that produce single outputs without dependencies
- Cannot be used for operations requiring intermediate steps or prerequisites
- Repeating the operation scrapps the workpiece

## Output
The specific output produced by the executed tool (e.g., output:form_core)

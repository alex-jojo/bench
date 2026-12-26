---
name: dependency-w01-r11
description: |
  Provisional Skill: Form Core Prerequisites with Direct Execution
---

### Provisional Skill: Form Core Prerequisites with Direct Execution

**Supported Rules:**
- To produce `output:form_core`, trigger the shared `direct-tool-execution` capability. This assumes all prerequisites for `form_core` are already validated and satisfied by prior steps.

**Applicability:**
- This skill delegates core-forming execution to the shared atomic operation. It requires explicit prerequisite validation (e.g., `treat_core`, `calibrate_bench`) to be completed before triggering.

**Unresolved Cases:**
- **Untested Possibility:** If prerequisites for `form_core` are not met, this skill will fail with a "missing_processing_prerequisite" error, requiring prior validation via `prerequisite-validation`.

**Alternative Explanations:**
- The `form_core` operation is fully delegated to the `direct-tool-execution` shared skill. Execution succeeds only when prerequisites are explicitly validated in prior steps.

## Workflow
1. [reuse skill: direct-tool-execution | when: form_core required | provides: output:form_core]
2. Confirm output availability via inspection
3. Submit via finish_work_order when the target output is achieved

## Verification
- Output is available in available_outputs after tool execution
- No missing_processing_prerequisite errors during execution

## Constraints / Guardrails
- Requires explicit prerequisite validation before execution
- Cannot be used for operations requiring intermediate steps or prerequisites
- Repeating the operation scrapps the workpiece

## Output
`output:form_core` produced via the shared `direct-tool-execution` capability

# Direct Core Formation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the formed core output directly when no prior processing operations are required, leveraging pre-supplied starting stock and completing required processing steps in order.

## Possible Strategies
Execute the core-forming station operation to generate the required output, then submit the completed product. This strategy assumes the treated core is pre-supplied and no additional steps are needed.

## Retrieved Lessons
- `form_core` directly produces the target output `output:form_core` when the treated core is available.
- `finish_work_order` is used to submit the product once the target output is achieved.
- The sequence of operations must follow the required dependencies (e.g., treated core must be present before forming).

## Execution Checklist
1. **Run form_core**: Execute the core-forming station to produce the formed core output.
2. **Verify Output**: Confirm `output:form_core` is present in available_outputs (optional but recommended).
3. **Submit via finish_work_order**: Use the submission tool to end the work order once the target is met.

## Cautions
- No prior processing steps are needed. Ensure `form_core` is the only required operation.
- Missing prerequisites (e.g., untreated core) would invalidate the workpiece, but the starting stock already includes the treated core.
- Repeating completed operations or using missing prerequisites permanently scraps the workpiece.
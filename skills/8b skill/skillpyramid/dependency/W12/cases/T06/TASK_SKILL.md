# Form Core Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `output:form_core` by directly executing the `form_core` tool when no prior processing steps are needed, leveraging the `direct-tool-execution` pattern.

## Possible Strategies
1. Confirm starting_stock has no prior operations via inspection.
2. Execute `form_core` tool directly using available resources.
3. Verify `output:form_core` is available through inspection.
4. Submit completed work using `finish_work_order` for local acceptance.

## Retrieved Lessons
- **direct-tool-execution**: Execute tools directly when their inputs are satisfied by starting_stock and no hidden prerequisites exist.
- **dependency-w12-r02**: Form core directly from treated stock (but treat_core is not required here as starting_stock is empty).
- **dependency-w12-r01**: Ensure starting_stock meets tool-specific input requirements (none needed for form_core).

## Execution Checklist
- **Inspect** the workpiece to confirm starting_stock has no prior operations.
- **Execute** `form_core` tool to produce `output:form_core`.
- **Inspect again** to verify `output:form_core` is available in available_outputs.
- **Submit** using `finish_work_order` to complete the local target.

## Cautions
- Ensure `work_units` (24 available) are sufficient for the `form_core` operation.
- Verify no hidden prerequisites (e.g., calibration, assembly) are required despite starting_stock indicating no prior operations.
- Do not execute if intermediate steps (e.g., `treat_core`, `calibrate_bench`) are implicitly required.

Current observations and environment feedback always override this skill.
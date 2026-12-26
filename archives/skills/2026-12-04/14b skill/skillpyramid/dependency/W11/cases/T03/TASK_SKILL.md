# Assemble-Unit-with-Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-assembly task to produce the `output:assemble_unit` by validating processing prerequisites and executing the assembly operation when all requirements are satisfied.

## Possible Strategies
1. Validate processing prerequisites using `validate-processing-prerequisites` to confirm no missing dependencies or redundant operations.
2. Execute `assemble_unit` directly if no prerequisites are required, as the starting stock is empty and no prior operations are listed.
3. Submit the completed workpiece using `finish_work_order` after confirming the target output is available.

## Retrieved Lessons
- **validate-processing-prerequisites**: Confirms required inputs for a processing step and prevents redundant operations. Ensures that no prior processing steps are erroneously repeated.
- **dependency-w11-r05**: Demonstrates that `assemble_unit` may require `output:form_core` as a prerequisite in certain contexts, but this is not applicable here since the starting stock is empty and no prior processing has been performed.

## Execution Checklist
1. Use `inspect` to read `available_outputs` and confirm the current state of the workpiece. Since starting stock is empty, `available_outputs` will be empty.
2. [reuse skill: validate-processing-prerequisites] to confirm that no prerequisites are required for `assemble_unit` and that no prior operations (e.g., `form_core`) have been performed.
3. If validation confirms no prerequisites are needed, execute `assemble_unit` to produce the target output.
4. Reinspect to confirm `output:assemble_unit` is available in `available_outputs`.
5. Use `finish_work_order` to submit the workpiece, as the target output is now present and no further steps are required.

## Cautions
- Do not execute `assemble_unit` without first validating prerequisites via `validate-processing-prerequisites`, even if starting stock is empty.
- Repeating completed operations (e.g., `form_core`) will irreversibly scrap the workpiece and end the order.
- Ensure that the submission tool `finish_work_order` is used only after `output:assemble_unit` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.
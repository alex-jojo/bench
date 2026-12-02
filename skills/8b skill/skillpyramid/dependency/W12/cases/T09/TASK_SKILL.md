# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a standardized sequence of direct tool executions to produce and deliver a qualified product, leveraging starting stock for efficiency.

## Possible Strategies
1. **Form Core**: Use `form_core` directly from starting stock.
2. **Shape Joint**: Execute `shape_joint` if `output:activate_joint` is present in starting stock.
3. **Assemble Unit**: Directly invoke `assemble_unit` after core and joint are ready.
4. **Package Unit**: Finalize with `package_unit` direct execution.
5. **Deliver**: Submit the completed product using `deliver`.

## Retrieved Lessons
- **direct-tool-execution**: Prioritize single-use tool calls with verified prerequisites.
- **dependency-w12-r10**: Sequential processing ensures tool dependencies are met.
- **dependency-w12-r16**: Terminal packaging operations (package_unit) require no intermediate steps.

## Execution Checklist
1. **Inspect** initial workpiece to confirm starting stock state.
2. Execute `form_core` directly (no prerequisites required).
3. Verify `output:form_core` via `inspect`.
4. Execute `shape_joint` if `output:activate_joint` is present in starting stock; otherwise, skip.
5. Confirm `output:shape_joint` availability.
6. Directly run `assemble_unit` using available outputs.
7. Validate `output:assemble_unit` via `inspect`.
8. Perform `package_unit` direct execution.
9. Ensure `output:package_unit` is produced.
10. Submit using `deliver` for final delivery acceptance.

## Cautions
- **Prerequisite Checks**: Always inspect before executing tools like `shape_joint` to confirm `output:activate_joint` exists.
- **Resource Management**: Monitor work units (24 available) and remaining calls (32) to avoid overuse.
- **No Repeats**: Avoid reusing completed operations like `form_core` or `assemble_unit` to prevent workpiece scrapping.
- **Terminal Steps**: `package_unit` and `deliver` are terminal; ensure all prior steps succeed before submission.

Current observations and environment feedback always override this skill.
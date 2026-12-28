# Assemble Unit Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the assembly-station output by directly executing the assembly process when the treated core is available in the starting stock.

## Possible Strategies
Execute the `assemble_unit` tool to generate the required output, as the treated core is already present in the starting stock. No additional processing steps are needed since the required output is explicitly defined and the starting stock provides the necessary input.

## Retrieved Lessons
- **product-manufacturing-process-workflow**: Core treatment and assembly sequence, but in this case, the treated core is pre-supplied, eliminating the need for core formation.
- **dependency-w08-r09**: Starting stock availability checks confirm the treated core is present, allowing direct assembly.

## Execution Checklist
1. **Check Available Resources**: Ensure the treated core is present in the starting stock.
2. **Run Assembly Process**: Execute the `assemble_unit` tool to produce the assembly-station output.
3. **Verify Output**: Confirm the output `output:assemble_unit` is generated.
4. **Submit Result**: Use the `finish_work_order` tool to submit the result and end the work order.

## Cautions
- Ensure the treated core is present; if missing, the assembly process cannot proceed.
- Do not attempt to reprocess already completed outputs (e.g., `form_core`) as it would scrap the workpiece.
- Use `finish_work_order` only when the assembly-station output is confirmed and meets the acceptance criteria.

Current observations and environment feedback always override this skill.
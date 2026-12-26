# Assembly-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly task to produce the `output:assemble_unit` via the assembly station, leveraging the pre-existing `output:treat_core` in starting stock.

## Possible Strategies
1. Validate prerequisites via inspection to confirm `output:treat_core` is available.
2. Execute `assemble_unit` if requirements are satisfied.
3. Submit the completed assembly-station output using `finish_work_order`.

## Retrieved Lessons
- **dependency-w05-r13** emphasizes validating core presence before assembly, confirming `output:activate_joint` and `output:shape_joint` are prerequisites in some contexts. However, this task's starting stock only includes `output:treat_core`, suggesting these may not be mandatory here.
- **dependency-w05-r16** highlights core dependency checks, but this task's target output (`assemble_unit`) appears to require only the treated core as input.
- **dependency-w05-r05** confirms core-processing validation patterns, but this task's simplified context allows direct assembly execution.

## Execution Checklist
1. **Inspect** to verify `output:treat_core` is in available outputs (already confirmed in starting stock).
2. **Execute** `assemble_unit` to produce `output:assemble_unit` (requires no additional inputs beyond `output:treat_core` in this context).
3. **Submit** via `finish_work_order` once `output:assemble_unit` is confirmed in available outputs.

## Cautions
- Ensure no unlisted prerequisites (e.g., `output:activate_joint`, `output:shape_joint`) are required for `assemble_unit` in this specific task context.
- Avoid redundant processing steps that could scrap the workpiece.
- Verify `finish_work_order` compatibility with `output:assemble_unit` as the target output.

Current observations and environment feedback always override this skill.
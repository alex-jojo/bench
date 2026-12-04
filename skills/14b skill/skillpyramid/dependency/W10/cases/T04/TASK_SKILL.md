# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:tune_unit` tuning-station output when foundational components (treated core, activated joint, formed core) are already present in starting stock.

## Possible Strategies
Directly execute the `tune_unit` operation since required prerequisites are already available in starting stock, then submit via `finish_work_order` to complete the work order.

## Retrieved Lessons
- **dependency-w10-r16** confirms that `tune_unit` requires foundational core/assembly outputs, but these are already present in starting stock.
- **core-formation-and-assembly-prerequisites** establishes that `output:form_core` and `output:assemble_unit` are foundational, but these are not required here as they are already available.
- **dependency-w10-r07** shows that `tune_unit` can be executed directly after foundational steps are complete.

## Execution Checklist
1. Confirm starting stock contains `output:treat_core`, `output:activate_joint`, and `output:form_core` (as specified in task instruction)
2. Execute `tune_unit` tool to produce `output:tune_unit`
3. Submit completed product via `finish_work_order` tool

## Cautions
- Ensure no missing prerequisites not listed in starting_stock (e.g., `output:shape_joint` or `output:calibrate_bench` if required)
- Avoid redundant processing of already-available outputs
- Prioritize minimal call usage by skipping unnecessary steps

Current observations and environment feedback always override this skill.
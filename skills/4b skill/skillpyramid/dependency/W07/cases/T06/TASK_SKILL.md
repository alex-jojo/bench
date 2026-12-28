# Assemble Unit Direct

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the assembly-station output (`output:assemble_unit`) using the pre-treated core from starting stock, bypassing unnecessary processing steps.

## Possible Strategies
- Directly call `assemble_unit` since the treated core is already available in starting stock.
- Submit via `finish_work_order` once the assembly output is generated.

## Retrieved Lessons
- **assembly-driven-manufacturing**: Core preparation (treated core) is already complete, eliminating the need for additional core processing.
- **dependency-w07-r07**: Processing steps beyond assembly are not required for this deliverable, as the starting stock includes the necessary core.
- **dependency-w07-r08**: The treated core in starting stock suffices for the final product, avoiding redundant steps like `form_core`.

## Execution Checklist
1. **Confirm treated core availability**: The starting stock includes `output:treat_core`, which is required for `assemble_unit`.
2. **Call `assemble_unit`**: Execute the assembly station to generate `output:assemble_unit`.
3. **Submit via `finish_work_order`**: Once the assembly output is produced, submit the completed product for acceptance.

## Cautions
- Ensure the treated core is present in starting stock; no additional core processing is required.
- Verify that work units (24 available) are sufficient for the `assemble_unit` operation.
- Do not perform unnecessary steps like `form_core` or `activate_joint` unless explicitly required by acceptance rules.
- If `assemble_unit` fails, check for missing prerequisites (e.g., work units) or system constraints.

Current observations and environment feedback always override this skill.
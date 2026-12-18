# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:assemble_unit` (assembly-station output) using the pre-existing `output:treat_core` from starting stock.

## Possible Strategies
1. Confirm `output:treat_core` is available from starting_stock
2. Execute `form_core` to generate `output:form_core`
3. Execute `shape_joint` to generate `output:shape_joint`
4. Execute `assemble_unit` using prerequisites from steps 2-3
5. Submit via `finish_work_order`

## Retrieved Lessons
- **dependency-w05-r05**: Reuse `treat_core` from starting stock, then sequence `form_core`, `shape_joint`, and `assemble_unit`
- **treat-core-formation**: Core treatment is foundational but already satisfied by starting stock
- **dependency-w05-r13**: `assemble_unit` requires `shape_joint` and `activate_joint` (already present in starting_stock)

## Execution Checklist
1. **Check Prerequisites**: Confirm `output:treat_core` is available (already present in starting_stock)
2. **Form Core**: Execute `form_core` (consumes 1 work unit) to generate `output:form_core`
3. **Shape Joint**: Execute `shape_joint` (consumes 1 work unit) to generate `output:shape_joint`
4. **Assemble Unit**: Execute `assemble_unit` (consumes 1 work unit) using `output:form_core` and `output:shape_joint`
5. **Submit**: Use `finish_work_order` to complete the work order

## Cautions
- Requires 3 work units (1 for each step)
- Ensure all prerequisites are met before executing `assemble_unit`
- Do not skip `form_core` or `shape_joint` as they are explicitly required by the acceptance rule
- Verify `inspect` confirms all outputs are available before submission
Current observations and environment feedback always override this skill.
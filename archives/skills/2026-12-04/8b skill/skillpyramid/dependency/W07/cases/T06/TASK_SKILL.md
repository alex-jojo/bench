# Produce Assembly-Station Output Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:assemble_unit` directly using the pre-existing `output:treat_core` from starting stock, bypassing unnecessary intermediate steps.

## Possible Strategies
1. Confirm `output:treat_core` is available via inspection (from starting_stock)
2. Execute `assemble_unit` using its designated operation
3. Submit the completed product using `finish_work_order`

## Retrieved Lessons
- **dependency-w07-r05**: Assemble_unit requires `form_core`, `treat_core`, `activate_joint`, and `shape_joint` as inputs. However, since `treat_core` is already present in starting_stock, we bypass intermediate steps.
- **dependency-w07-r02**: Directly use pre-treated core in starting_stock to avoid redundant processing
- **dependency-w07-r01**: Recognize `treat_core` as a valid starting material for assembly

## Execution Checklist
- [ ] **Inspect** available_outputs to confirm `output:treat_core` is present (from starting_stock)
- [ ] **Execute** `assemble_unit` tool to produce `output:assemble_unit` (costs 1 work unit)
- [ ] **Submit** using `finish_work_order` when `output:assemble_unit` appears in available_outputs

## Cautions
- Assumes `output:treat_core` is the only required input; missing prerequisites will cause failure
- Requires explicit confirmation of `output:treat_core` availability via inspection
- Processing is single-use; repeating this operation scraps the workpiece
- Ensure sufficient work_units (minimum 1 required for `assemble_unit`)

Current observations and environment feedback always override this skill.
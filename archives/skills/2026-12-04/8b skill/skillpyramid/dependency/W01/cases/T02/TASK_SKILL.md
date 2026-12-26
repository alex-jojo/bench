# Product-Luma Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-luma by sequentially executing core formation, joint activation/shaping, unit assembly, and final validation steps while reusing available outputs.

## Possible Strategies
1. Execute core formation (`form_core`) and joint activation/shaping (`shape_joint`, `activate_joint`) in sequence
2. Assemble unit with formed core and activated joint (`assemble_unit`)
3. Validate all required outputs through inspection
4. Submit final product using `finish_work_order`

## Retrieved Lessons
- **direct-single-output-processing**: Execute tools for single outputs when no prerequisites are required
- **dependency-w01-r05**: Sequential processing for product-luma requires `form_core → activate_joint → shape_joint → assemble_unit` workflow
- **dependency-w01-r16**: Tuning requires calibration prerequisite (`calibrate_bench`) which is not needed here
- **dependency-w01-r06**: Calibration (`calibrate_bench`) is not required for this workflow

## Execution Checklist
- [ ] Use `form_core` to produce formed core
- [ ] Inspect to confirm `output:form_core` is available
- [ ] Use `shape_joint` to produce shaped joint
- [ ] Inspect to confirm `output:shape_joint` is available
- [ ] Use `activate_joint` to produce activated joint
- [ ] Inspect to confirm `output:activate_joint` is available
- [ ] Use `assemble_unit` to produce assembly-station output
- [ ] Inspect to confirm `output:assemble_unit` is available
- [ ] Use `tune_unit` to produce tuning-station output
- [ ] Inspect to confirm all required outputs are available
- [ ] Submit using `finish_work_order` when product-luma acceptance rules are satisfied

## Cautions
- Ensure all prerequisites are met before processing
- Avoid repeating completed operations to prevent workpiece scrap
- Monitor work_units (24 available) and remaining_calls (32)
- Validate outputs through inspection before submission
- This workflow assumes no calibration (`calibrate_bench`) is required for product-luma
- If any step fails, restart from the last confirmed successful operation
# Product Nova Production Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified `product-nova` by sequentially assembling core components, calibrating, tuning, and packaging the final product.

## Possible Strategies
1. Use pre-existing `activate_joint` and `treat_core` from starting stock
2. Generate `shape_joint` directly from `activate_joint` (no core treatment needed)
3. Form core using `shape_joint`, `activate_joint`, and `treat_core`
4. Assemble unit with formed core
5. Complete calibration, tuning, and packaging
6. Submit final product via `finish_work_order`

## Retrieved Lessons
- **dependency-w08-r04**: Direct shaping of activated joint without redundant core treatment
- **dependency-w08-r11**: Core formation requires shaped joint, activated joint, and treated core
- **dependency-w08-r18**: Final product requires assembly, calibration, tuning, and packaging

## Execution Checklist
1. **Verify prerequisites**:
   - Confirm `activate_joint` and `treat_core` are present in starting stock
   - Check `shape_joint` is not already available

2. **Create shaped joint**:
   - Run `shape_joint` tool to produce `output:shape_joint`
   - Inspect available_outputs to confirm `shape_joint` is present

3. **Form core**:
   - Run `form_core` tool with `shape_joint`, `activate_joint`, and `treat_core`
   - Inspect available_outputs to confirm `form_core` is present

4. **Assemble unit**:
   - Run `assemble_unit` tool with `form_core`
   - Inspect available_outputs to confirm `assemble_unit` is present

5. **Calibrate bench**:
   - Run `calibrate_bench` tool
   - Inspect available_outputs to confirm `calibrate_bench` is present

6. **Tune unit**:
   - Run `tune_unit` tool
   - Inspect available_outputs to confirm `tune_unit` is present

7. **Package unit**:
   - Run `package_unit` tool
   - Inspect available_outputs to confirm `package_unit` is present

8. **Final submission**:
   - Run `finish_work_order` to submit `product-nova` with all required outputs
   - Verify all outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are confirmed

## Cautions
- Do not repeat any processing steps with already present outputs
- Ensure all required outputs are verified via inspection before submission
- Missing any post-assembly steps (calibration/tuning/packaging) will fail delivery
- Reusing tools after outputs are already present causes permanent failure

Current observations and environment feedback always override this skill.
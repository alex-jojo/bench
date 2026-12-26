# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core preparation, joint activation, assembly, calibration, tuning, and packaging in sequence to meet delivery requirements.

## Possible Strategies
1. Use pre-existing `form_core` and `treat_core` from starting stock
2. Execute sequential processing: `activate_joint` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`
3. Verify all required outputs are available before final submission

## Retrieved Lessons
- **Core Formation**: `form_core` requires `treat_core` from starting stock (already available)
- **Joint Activation**: `activate_joint` must be executed before `shape_joint`
- **Assembly Flow**: `assemble_unit` depends on both `form_core` and `shape_joint`
- **Calibration Dependency**: `calibrate_bench` is required before `tune_unit`
- **Final Submission**: `deliver` requires all intermediate outputs to be available

## Execution Checklist
1. **Confirm Starting Stock**: Verify `form_core` and `treat_core` are available
2. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`
3. **Shape Joint**: Run `shape_joint` to generate `output:shape_joint` (requires `activate_joint`)
4. **Assemble Unit**: Apply `assemble_unit` to create `output:assemble_unit` (requires `form_core` and `shape_joint`)
5. **Calibrate Bench**: Use `calibrate_bench` to produce `output:calibrate_bench`
6. **Tune Unit**: Execute `tune_unit` to generate `output:tune_unit` (requires `assemble_unit` and `calibrate_bench`)
7. **Package Unit**: Run `package_unit` to create `output:package_unit` (requires all prior outputs)
8. **Submit Delivery**: Use `deliver` to complete the product delivery task (requires all outputs)

## Cautions
- Starting stock already includes `form_core` and `treat_core` - do not reprocess
- Ensure all required outputs are available before submission
- Resource limits (24 work units) may affect processing order
- Repeating completed operations will permanently scrap the workpiece
- Omitting any step (e.g., `calibrate_bench`) prevents delivery
- Verify `inspect` reports all required outputs before final submission

Current observations and environment feedback always override this skill.
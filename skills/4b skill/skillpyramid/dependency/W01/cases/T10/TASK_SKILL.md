# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured sequence of processing steps required to produce and deliver a qualified product, ensuring all intermediate outputs are generated in defined order.

## Possible Strategies
Follow the canonical product assembly workflow starting from the pre-treated core, executing required processing steps in defined order. Skip redundant steps (e.g., treat_core) when pre-supplied inputs are available.

## Retrieved Lessons
- **product-assembly-workflow**: Core processing sequence (form_core → activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit)
- **dependency-w01-r05**: Treated core is pre-supplied, eliminating the need for treat_core processing
- **dependency-w01-r09**: All required outputs (form_core, activate_joint, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit) must be present for delivery

## Execution Checklist
1. Run core-forming station: form_core
2. Run joint-activation station: activate_joint
3. Run joint-shaping station: shape_joint
4. Run assembly station: assemble_unit
5. Run fixture calibration: calibrate_bench
6. Run tuning station: tune_unit
7. Run packaging station: package_unit
8. Submit product for delivery: deliver

## Cautions
- Maintain strict processing order: form_core must precede activate_joint, which precedes shape_joint, and so on
- Verify all outputs are present in available_outputs before submission
- Do not skip required steps (e.g., calibrate_bench, package_unit) as they are explicitly required for delivery
- Inspect available_outputs after each processing step to confirm success
- Use "deliver" only when all required outputs are present
- Work units are consumed sequentially; plan accordingly
- Repeating completed operations scraps the workpiece

Current observations and environment feedback always override this skill.
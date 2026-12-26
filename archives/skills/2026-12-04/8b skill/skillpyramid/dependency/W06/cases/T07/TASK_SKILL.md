# Produce Qualified Product-Vela

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `product-vela` output by completing the required processing steps: shaping the joint and calibrating the bench, then submitting the completed product.

## Possible Strategies
1. Use the existing `output:activate_joint` from starting stock to produce `output:shape_joint`.
2. Calibrate the bench to generate `output:calibrate_bench`.
3. Submit the product via `finish_work_order` once both required outputs are available.

## Retrieved Lessons
- **dependency-w06-r06**: Confirms `shape_joint` and `calibrate_bench` are sufficient for `product-vela` acceptance.
- **reuse-shape-joint**: Requires `output:activate_joint` (already present) to produce `output:shape_joint`.
- **dependency-w06-r02**: Validates that `form_core` and `treat_core` in starting stock are irrelevant to this target.

## Execution Checklist
1. **Verify Inputs**: Confirm `output:activate_joint` is present in starting_stock.
2. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint`.
3. **Inspect**: Use `inspect` to validate intermediate state compliance.
4. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench`.
5. **Submit**: Execute `finish_work_order` to submit the product for acceptance.

## Cautions
- Do not skip `inspect` after `shape_joint`—it ensures state compliance.
- Avoid repeating completed operations (e.g., `shape_joint` again) to prevent workpiece scrap.
- Ensure `output:shape_joint` and `output:calibrate_bench` are available before submitting.
Current observations and environment feedback always override this skill.
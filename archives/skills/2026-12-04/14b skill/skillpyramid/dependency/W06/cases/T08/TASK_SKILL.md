# Assembly-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly task to generate the required `output:assemble_unit` when the `output:treat_core` is already present in starting stock.

## Possible Strategies
Directly execute the `assemble_unit` operation since the treated core is already present and no other prerequisites are indicated as required. Verify work units and ensure no redundant operations are performed.

## Retrieved Lessons
- **product-assembly-delivery-workflow**: High-level pattern for composing core treatment, joint activation, calibration, assembly, tuning, and packaging into a unified product delivery schema.
- **dependency-w06-r14**: Assembly-Station Prerequisites validation confirms that `assemble_unit` may require additional steps like `calibrate_bench` or `tune_unit` depending on context.
- **dependency-w06-r05**: Assembly-Station Output Production methodology suggests delegation to broader workflows when needed.

## Execution Checklist
1. **Verify Starting Stock**: Confirm `output:treat_core` is available in starting_stock.
2. **Check Prerequisites**: Use `inspect` to ensure no missing prerequisites for `assemble_unit` (e.g., `output:activate_joint`, `output:shape_joint`).
3. **Execute Assembly**: Run `assemble_unit` to produce the required `output:assemble_unit`.
4. **Confirm Output**: Use `inspect` to verify `output:assemble_unit` is present in available_outputs.
5. **Submit Work Order**: Use `finish_work_order` to submit the completed workpiece.

## Cautions
- Ensure no missing prerequisites for `assemble_unit` (e.g., `calibrate_bench`, `tune_unit`) are required based on environment feedback.
- Verify work units are sufficient before executing `assemble_unit`.
- Avoid repeating operations that could scrap the workpiece (e.g., re-running `treat_core` if already present).

Current observations and environment feedback always override this skill.
# Product-Nova Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To assemble a qualified product-nova using pre-processed activated joint and treated core, completing missing steps through core formation, joint shaping, assembly, calibration, tuning, and packaging.

## Possible Strategies
1. Process the core using `form_core` to generate the required formed core output.
2. Shape the activated joint using `shape_joint`.
3. Assemble the unit using `assemble_unit` with the formed core and shaped joint.
4. Calibrate the bench using `calibrate_bench`.
5. Tune the unit using `tune_unit`.
6. Package the unit using `package_unit`.
7. Submit the final product via `finish_work_order`.

## Retrieved Lessons
- **assembly-driven-manufacturing**: Requires sequential core preparation (form_core), joint shaping (shape_joint), assembly (assemble_unit), calibration (calibrate_bench), and packaging (package_unit).
- **dependency-w07-r08**: Confirms `form_core` is required even with pre-processed treated core, and `shape_joint` is necessary for the activated joint.
- **dependency-w07-r17**: Highlights that `package_unit` depends on `assemble_unit` and `tune_unit`, which must be completed in order.

## Execution Checklist
1. **form_core**: Run the core-forming station to produce `output:form_core` (required for assembly).
2. **shape_joint**: Run the joint-shaping station to produce `output:shape_joint` (using pre-processed `output:activate_joint`).
3. **assemble_unit**: Run the assembly station to produce `output:assemble_unit` (using `form_core` and `shape_joint`).
4. **calibrate_bench**: Run fixture calibration to produce `output:calibrate_bench` (required for final validation).
5. **tune_unit**: Run the tuning station to produce `output:tune_unit` (dependent on assembly and calibration).
6. **package_unit**: Run the packaging station to produce `output:package_unit` (requires `assemble_unit` and `tune_unit`).
7. **finish_work_order**: Submit the final product for acceptance when all required outputs are available.

## Cautions
- Missing prerequisites (e.g., unprocessed core or joint) will permanently scrap the workpiece.
- Monitor work units: `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` each cost 1 work unit.
- `package_unit` requires both `assemble_unit` and `tune_unit` to be completed in order.
- `finish_work_order` must be used only when all acceptance rules (including `package_unit`) are satisfied.
- Calibration (`calibrate_bench`) is mandatory for final delivery acceptance, even if not explicitly listed in starting stock.

Current observations and environment feedback always override this skill.
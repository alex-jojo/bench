# Sequential Vela Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level framework for staged product assembly involving core and joint processing, calibration, tuning, and packaging to satisfy product acceptance rules.

## Possible Strategies
1. **Core Formation**: Execute `form_core` to shape the pre-existing treated core into a formed core.
2. **Joint Shaping**: Use `shape_joint` to create the required shaped joint from the pre-existing activated joint.
3. **Assembly**: Run `assemble_unit` to combine the formed core and shaped joint.
4. **Calibration**: Perform `calibrate_bench` to ensure dimensional accuracy.
5. **Tuning**: Execute `tune_unit` to finalize product performance characteristics.
6. **Packaging**: Complete `package_unit` to prepare the product for delivery.
7. **Submission**: Use `finish_work_order` to submit the product for acceptance.

## Retrieved Lessons
- **hierarchical-sequential-core-joint-assembly**: Core/joint processing sequence with calibration/tuning/packaging workflow.
- **sequential-product-assembly**: Staged processing of cores and joints followed by calibration, tuning, and packaging.

## Execution Checklist
1. **Form Core**: Run `form_core` (requires `treated_core` from starting stock).
2. **Shape Joint**: Run `shape_joint` (requires `activated_joint` from starting stock).
3. **Assemble Unit**: Run `assemble_unit` (requires `shape_joint` and `treated_core`).
4. **Calibrate Bench**: Run `calibrate_bench` (no explicit prerequisites listed).
5. **Tune Unit**: Run `tune_unit` (requires outputs from prior steps).
6. **Package Unit**: Run `package_unit` (requires assembled unit and calibration).
7. **Submit Product**: Run `finish_work_order` (requires all prior outputs).

## Cautions
- **Prerequisite Check**: Ensure all required outputs are available before proceeding to the next step.
- **Work Unit Allocation**: Each processing step consumes 1 work unit; monitor remaining resources.
- **Redundancy Avoidance**: Do not repeat operations; each step is irreversible.
- **Submission Timing**: Only use `finish_work_order` after all required outputs are confirmed in `available_outputs`.
- **Error Handling**: If a step fails due to missing prerequisites, the workpiece is invalidated and the order ends.

Current observations and environment feedback always override this skill.
# Product Nova Assembly and Packaging

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble and package components using pre-existing treated core, activated joint, and formed core outputs to produce a qualified product-nova.

## Possible Strategies
1. Process the joint to shape it using the pre-existing activated joint.
2. Assemble the unit using the formed core and shaped joint.
3. Calibrate the fixture and tune the assembled unit.
4. Package the completed unit for delivery.
5. Submit the final product via finish_work_order.

## Retrieved Lessons
- **Sequential Processing**: Core treatment → forming → joint activation → joint shaping → assembly → calibration → tuning → packaging (dependency-w01-r09).
- **Pre-Supplied Inputs**: Treated core, activated joint, and formed core are already available (dependency-w01-r09).
- **Required Outputs**: All outputs from `form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` must be present (product-assembly-workflow).

## Execution Checklist
1. **Shape the joint**: Run `shape_joint` to generate `output:shape_joint` (requires `output:activate_joint` from starting stock).
2. **Assemble the unit**: Run `assemble_unit` to generate `output:assemble_unit` (requires `output:form_core` and `output:shape_joint`).
3. **Calibrate the fixture**: Run `calibrate_bench` to generate `output:calibrate_bench`.
4. **Tune the unit**: Run `tune_unit` to generate `output:tune_unit` (requires `output:assemble_unit`).
5. **Package the unit**: Run `package_unit` to generate `output:package_unit` (requires `output:tune_unit` and `output:assemble_unit`).
6. **Submit for acceptance**: Run `finish_work_order` to confirm all required outputs (`product-nova`) are present.

## Cautions
- **Irreversible Processing**: Once a step is completed, it cannot be repeated. Missing any output invalidates the product.
- **Resource Management**: Each processing step consumes 1 work unit. Monitor remaining work units (24 initially) and calls (32 remaining).
- **Order Dependency**: Steps must follow the sequence: `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit`.
- **Pre-Supplied Inputs**: Do not reprocess `treat_core`, `form_core`, or `activate_joint` as they are already available.
- **Final Inspection**: Use `inspect` to verify all required outputs are present before submission.

Current observations and environment feedback always override this skill.
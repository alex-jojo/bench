# Produce and Deliver Qualified Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver one qualified product by sequentially executing required processing steps using the available tools.

## Possible Strategies
1. Use the pre-existing treated core from starting stock.
2. Execute core formation (form_core) to generate required outputs.
3. Perform joint shaping (shape_joint) and activation (activate_joint) to prepare components.
4. Assemble the unit using shaped joint and activated joint.
5. Calibrate the bench and tune the unit for quality assurance.
6. Package the final product.
7. Submit the product for delivery using the deliver tool.

## Retrieved Lessons
- **dependency-w05-r08**: Sequential processing with core formation ensures all dependencies are met before delivery.
- **treat-core-formation**: Core treatment is foundational but already available in starting stock.
- **dependency-w05-r05**: Reuse of pre-existing core treatment output streamlines the workflow.
- **dependency-w05-r14**: Assemble_unit requires calibrate_bench, form_core, and activate_joint, which must be completed before submission.

## Execution Checklist
1. **Verify treated core availability** (already present in starting stock).
2. **Run `form_core`** to produce `output:form_core` (requires 1 work unit).
3. **Run `shape_joint`** to produce `output:shape_joint` (requires 1 work unit).
4. **Run `activate_joint`** to produce `output:activate_joint` (requires 1 work unit).
5. **Run `assemble_unit`** (requires `output:shape_joint` and `output:activate_joint` from steps 3-4; consumes 1 work unit).
6. **Run `calibrate_bench`** to produce `output:calibrate_bench` (requires 1 work unit).
7. **Run `tune_unit`** (requires `output:assemble_unit` and `output:calibrate_bench` from steps 5-6; consumes 1 work unit).
8. **Run `package_unit`** (requires all prior outputs; consumes 1 work unit).
9. **Submit via `deliver`** (requires all outputs except `output:treat_core` and `output:form_core`, which are already available).

## Cautions
- **Work unit limits**: 24 units are available; 7 units will be consumed by processing steps.
- **Dependency order**: Skipping steps (e.g., `form_core`) will fail `assemble_unit` due to missing prerequisites.
- **Redundancy**: Avoid repeating steps like `treat_core` or `calibrate_bench` to prevent workpiece scrap.
- **Submission validation**: Ensure all outputs are in `available_outputs` before using `deliver`.

Current observations and environment feedback always override this skill.
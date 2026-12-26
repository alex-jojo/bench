# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured sequential decomposition of tasks to produce a qualified product through core processing, joint activation, assembly, calibration, and final packaging.

## Possible Strategies
1. Begin with the pre-existing treated core.
2. Execute core-forming and joint-activation steps to generate required intermediate outputs.
3. Proceed through joint-shaping, assembly, calibration, tuning, and packaging.
4. Finalize with delivery submission.

## Retrieved Lessons
- **product-creation-workflow**: Core processing (treat_core → form_core) and joint activation (activate_joint → shape_joint) are critical for product qualification.
- **dependency-w01-r08**: The sequence shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver is sufficient when starting stock includes treated_core, form_core, and activate_joint.
- **dependency-w01-r05**: Qualified product requirements are met by the presence of assemble_unit and treat_core, with minimal steps to ensure acceptance.

## Execution Checklist
1. **Verify starting stock**: Confirm treated_core is available (already present).
2. **Run form_core**: Execute core-forming to generate form_core output.
3. **Run activate_joint**: Activate joint to produce activate_joint output.
4. **Run shape_joint**: Shape joint using activate_joint output.
5. **Run assemble_unit**: Assemble unit with treated_core and form_core.
6. **Run calibrate_bench**: Calibrate fixture for final steps.
7. **Run tune_unit**: Tune unit for optimal performance.
8. **Run package_unit**: Package assembled unit for delivery.
9. **Submit for delivery**: Use `deliver` tool to complete the work order.

## Cautions
- **No redundant operations**: Skip steps that have already been completed (e.g., if form_core is already present).
- **Prerequisite checks**: Ensure all inputs are available before executing a processing step.
- **Resource constraints**: Monitor work units and remaining calls to avoid overuse.
- **Final verification**: Confirm all required outputs are present before submission.

Current observations and environment feedback always override this skill.
# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provide a structured workflow to produce and deliver a qualified product using available core and joint processing tools, starting with pre-supplied treated and formed core outputs.

## Possible Strategies
1. **Activate Joint**: Use the `activate_joint` tool to generate the `output:activate_joint` required for joint shaping.
2. **Shape Joint**: Apply the `shape_joint` tool to the activated joint to produce the `output:shape_joint`.
3. **Assemble Unit**: Combine the shaped joint with pre-supplied core components using the `assemble_unit` tool.
4. **Calibrate Bench**: Perform fixture calibration to prepare for final adjustments.
5. **Tune Unit**: Adjust the assembled unit to meet qualification standards.
6. **Package Unit**: Package the tuned unit for delivery.
7. **Deliver Product**: Submit the packaged unit for acceptance via the `deliver` tool.

## Retrieved Lessons
- **product-creation-workflow**: Core processing (treat_core → form_core) is already complete, so focus on joint activation and assembly.
- **dependency-w01-r08**: The sequence `shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver` is sufficient when starting stock includes treated_core, formed_core, and activate_joint.
- **dependency-w01-r05**: The final `finish_work_order` submission confirms product qualification when required outputs (assemble_unit, treat_core) are present.

## Execution Checklist
1. **Check Prerequisites**: Ensure `output:activate_joint` is available before proceeding to `shape_joint`.
2. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.
3. **Shape Joint**: Run `shape_joint` using `output:activate_joint` as input.
4. **Assemble Unit**: Run `assemble_unit` with pre-supplied `treat_core` and `form_core`.
5. **Calibrate Bench**: Run `calibrate_bench` to prepare for final adjustments.
6. **Tune Unit**: Run `tune_unit` to refine the assembled unit.
7. **Package Unit**: Run `package_unit` to prepare the product for delivery.
8. **Deliver Product**: Use `deliver` to submit the packaged unit for acceptance.

## Cautions
- **Prerequisite Checks**: Ensure all required inputs are available before executing each step to avoid workflow failure.
- **Resource Management**: Track work units and remaining calls to avoid exceeding limits.
- **Avoid Redundancy**: Do not repeat operations that have already been completed.
- **Final Verification**: Confirm all required outputs (`output:package_unit`, `output:assemble_unit`, etc.) are present before submission.
- **Environment Feedback**: Adapt the sequence based on real-time observations and tool responses.
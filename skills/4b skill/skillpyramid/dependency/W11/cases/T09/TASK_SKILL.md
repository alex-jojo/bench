# Product Delivery Sequential Operations

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute required processing steps in order to meet product delivery acceptance criteria, ensuring all prerequisite outputs are available before proceeding to the next stage. Finalize with delivery submission after fulfilling all acceptance rules.

## Possible Strategies
1. Begin with `activate_joint` to generate the initial `activated_joint` output.
2. Proceed to `shape_joint` using the generated `activated_joint`.
3. Follow with `calibrate_bench` to prepare the fixture.
4. Execute `tune_unit` to adjust the unit.
5. Perform `treat_core` to prepare the core for forming.
6. Run `form_core` using the treated core output.
7. Assemble the unit with `assemble_unit`.
8. Package the completed unit using `package_unit`.
9. Submit the final product via `deliver` once all outputs are validated.

## Retrieved Lessons
- **product-delivery-acceptance-schema**: Ensure all outputs in the acceptance rule are present before submission.
- **dependency-w11-r07**: Follow the sequence of `shape_joint`, `calibrate_bench`, `tune_unit`, and `finish_work_order` for successful submission.
- **product-delivery-validation-schema**: Validate all required outputs via `inspect` before submission.

## Execution Checklist
1. **activate_joint**: Run the joint-activation station to produce `activated_joint`.
2. **shape_joint**: Use `activated_joint` to shape the joint.
3. **calibrate_bench**: Calibrate the fixture for precision.
4. **tune_unit**: Adjust the unit to meet specifications.
5. **treat_core**: Prepare the core for forming.
6. **form_core**: Create the core using the treated core.
7. **assemble_unit**: Assemble the unit with the core and joint.
8. **package_unit**: Package the completed unit.
9. **deliver**: Submit the product for delivery acceptance.

## Cautions
- Ensure processing order is strictly followed; missing or out-of-order steps invalidate the workpiece.
- Monitor work units and calls to avoid resource exhaustion.
- Use `inspect` to verify all outputs are present before submission.
- Do not repeat completed operations or skip prerequisites, as this scraps the workpiece.
- The sequence of `shape_joint`, `calibrate_bench`, and `tune_unit` is critical for success.
- Always check `available_outputs` to confirm all required outputs are present before final submission.
# Activate Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the activated joint output by executing the activate_joint tool when prerequisites (treated core and calibrated fixture) are available in starting stock.

## Possible Strategies
1. Execute the activate_joint tool directly since its prerequisites are already present in the starting stock.
2. Submit the completed product via finish_work_order once the activated joint output is generated.

## Retrieved Lessons
- **Sequential Product Validation Workflow**: Confirms that activate_joint is part of a joint preparation step requiring prerequisite outputs.
- **Dependency-w04-r02**: Validates that treated_core and calibrated_fixture are pre-supplied, allowing direct execution of activate_joint.
- **Product-Processing Workflow**: Guides the use of activate_joint as a standalone step when no additional processing is required.

## Execution Checklist
1. **Check Prerequisites**: Confirm treated_core and calibrated_fixture are available in starting stock (already verified).
2. **Execute Tool**: Run `activate_joint` to generate output:activate_joint.
3. **Verify Output**: Ensure output:activate_joint is produced and available_outputs includes it.
4. **Submit Product**: Use `finish_work_order` to submit the completed product, as no further processing is required.

## Cautions
- **Work Unit Availability**: Ensure at least 1 work unit remains for tool execution (24 available initially).
- **No Redundant Steps**: Do not perform additional processing (e.g., shape_joint, assemble_unit) as they are not required for this target.
- **Submission Timing**: Submit via `finish_work_order` immediately after activate_joint completes to avoid unnecessary calls.

Current observations and environment feedback always override this skill.
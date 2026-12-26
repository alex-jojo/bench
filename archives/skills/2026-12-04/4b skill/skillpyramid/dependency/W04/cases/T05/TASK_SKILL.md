# Activate Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:activate_joint` by directly activating the joint using the pre-existing treated core input.

## Possible Strategies
1. **Direct Activation**: Use the available `treated_core` to trigger the `activate_joint` tool, which directly produces the required output.
2. **Validation**: Confirm the availability of the treated core and execute the activation step without additional prerequisites.

## Retrieved Lessons
- **dependency-w04-r03**: The core-activation workflow confirms that `treat_core` is a prerequisite for `activate_joint`, which is already available.
- **dependency-w04-r08**: Pre-existing outputs in starting stock (e.g., `treated_core`) eliminate the need for redundant processing steps.

## Execution Checklist
1. **Check Treated Core Availability**: Confirm `treated_core` is present in `available_outputs` (already satisfied per starting stock).
2. **Execute Joint Activation**: Run `activate_joint` to produce `output:activate_joint`.
3. **Submit Completed Product**: Use `finish_work_order` to submit the product for acceptance, as no further processing is required.

## Cautions
- **No Redundant Steps**: Avoid unnecessary tool calls (e.g., `form_core`, `shape_joint`) since they are not required for this target.
- **Resource Management**: Ensure sufficient work units (24 available) for the single `activate_joint` step.
- **Submission Timing**: Submit immediately after activation to avoid delays or resource exhaustion.

Current observations and environment feedback always override this skill.
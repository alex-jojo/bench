# Produce Activated Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the activated joint output by leveraging the existing treated core stock, following required processing steps.

## Possible Strategies
1. **Core Preparation**: Use the core-preparation-sequence to form the core from the available treated core.
2. **Joint Activation**: Execute the joint-activation process to produce the required activated joint output.
3. **Submission**: Finalize the work order once the activated joint is confirmed.

## Retrieved Lessons
- **Core Preparation**: The core-preparation-sequence ensures the formed core is available for subsequent steps.
- **Activation Dependency**: The activate_joint tool requires the shaped joint as input, which must be produced via shape_joint.
- **Submission**: Use finish_work_order to submit the activated joint output once all prerequisites are met.

## Execution Checklist
1. **Verify Treated Core Availability**: Confirm output:treat_core is present in starting_stock.
2. **Execute Core Preparation**:
   - Run `form_core` to produce output:form_core using the available treated core.
3. **Shape Joint**:
   - Run `shape_joint` to produce output:shape_joint using the formed core.
4. **Activate Joint**:
   - Run `activate_joint` to produce output:activate_joint using the shaped joint.
5. **Confirm Completion**:
   - Use `inspect` to verify output:activate_joint is available in available_outputs.
6. **Submit Work Order**:
   - Use `finish_work_order` to submit the activated joint output for acceptance.

## Cautions
- **Missing Prerequisites**: Omitting core preparation or joint shaping will fail activation.
- **Resource Constraints**: Ensure sufficient work units (starting at 24) for all steps.
- **Order Dependency**: Steps must be executed in sequence; skipping any step will invalidate subsequent operations.
- **Submission Requirement**: Final submission via `finish_work_order` is mandatory to complete the work order.
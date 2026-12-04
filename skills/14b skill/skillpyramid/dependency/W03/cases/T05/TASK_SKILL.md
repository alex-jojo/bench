# Activate Joint with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the activated joint output (output:activate_joint) by validating prerequisites and executing the activation step when the treated core output is already present in the starting stock.

## Possible Strategies
1. Validate prerequisites using shared validation step
2. Execute activate_joint directly if prerequisites are satisfied
3. Submit result via finish_work_order

## Retrieved Lessons
- **prerequisite-validation-for-processing-steps**: Verify required outputs/dependencies are available before executing any processing step
- **dependency-w03-r03**: Direct Activation for Target Output with Prerequisite Validation via Shared Step (confirmed that activate_joint can be executed directly when no prior processing is required)

## Execution Checklist
1. [reuse skill: prerequisite-validation-for-processing-steps | when: before executing activate_joint | provides: validation confirmation]
   - Confirm no missing prerequisites for activate_joint
   - Verify work units are sufficient (minimum 1 unit required)
2. Execute `activate_joint` tool to generate output:activate_joint
   - Consumes 1 work unit
   - Produces required output
3. [inspect] to confirm output:activate_joint is available in available_outputs
4. Submit via `finish_work_order` when target is met

## Cautions
- Ensure no missing prerequisites for activate_joint operation (validate using shared skill)
- Avoid repeating completed operations to prevent scrapping the workpiece
- Verify work units are sufficient for processing steps (minimum 1 unit required for activate_joint)
- Do not assume dependencies between activate_joint and other tools unless explicitly required by acceptance rules

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: prerequisite-validation-for-processing-steps | when: the workflow needs prerequisite-validation-for-processing-steps | provides: Verify required outputs/dependencies are available before executing any processing step]
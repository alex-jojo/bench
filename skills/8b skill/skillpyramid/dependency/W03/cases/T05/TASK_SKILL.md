# Direct Activation of Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the activated joint output (`output:activate_joint`) directly when the treated core is available in starting stock, with no additional processing required.

## Possible Strategies
1. Execute the `activate_joint` tool directly since the treated core is already present in starting stock and no other processing steps are required.
2. Verify output availability via inspection before submission.

## Retrieved Lessons
- **direct-tool-execution**: Execute single tool directly to produce target output without prerequisites.
- **dependency-w03-r12**: Activate joint before shaping (though shaping isn't required here).
- **product-luma-assembly**: Confirm that `activate_joint` is a standalone step when only the activated joint output is needed.

## Execution Checklist
1. **Confirm Treated Core Availability**: Verify `output:treat_core` is present in starting stock (already confirmed in task instruction).
2. **Execute `activate_joint`**: Run the joint-activation station to produce `output:activate_joint`.
3. **Inspect Outputs**: Use `inspect` to confirm `output:activate_joint` is available in `available_outputs`.
4. **Submit Work Order**: Use `finish_work_order` to submit the completed activated joint output.

## Cautions
- Ensure the treated core is confirmed present in starting stock; no other processing steps are needed.
- Do not attempt to reprocess `treat_core` or other outputs as they are not required for this task.
- Verify `output:activate_joint` is available before submission to avoid invalid workpiece rejection.
# Shape Joint Direct Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the shaped joint output directly when the activated joint is available in the starting stock.

## Possible Strategies
- Execute the shape_joint tool directly if the activated joint is present in the starting stock.
- If the activated joint is not available, first activate it using the activate_joint tool before shaping.

## Retrieved Lessons
- **shape_joint**: Directly produce the shaped joint output when the activated joint is available.
- **dependency-w02-r04**: The shape_joint tool can be executed directly if the activated joint is in the starting stock.

## Execution Checklist
1. **Check for Activated Joint**: Verify if `output:activate_joint` is available in the starting stock.
   - If present, proceed to step 2.
   - If not present, execute `activate_joint` to produce `output:activate_joint`.
2. **Execute Shape Joint**: Run the `shape_joint` tool to produce `output:shape_joint`.
3. **Submit Product**: Use `finish_work_order` to submit the completed product.

## Cautions
- Ensure sufficient work units (24 available) and remaining calls (32) are preserved for submission.
- If the activated joint is not in the starting stock, activating it is required before shaping.
- Always verify the availability of prerequisites before executing any tool.
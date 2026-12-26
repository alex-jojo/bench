# Install Print Ready Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to fulfill the target output of "print_ready" with minimal steps, leveraging existing components in starting_stock.

## Possible Strategies
1. Directly install the required `print_ready` component since it is the sole requested output
2. Verify that no dependencies for `print_ready` exist in the task context
3. Submit immediately after installation since no additional components are required

## Retrieved Lessons
- **dependency-cu04-cu04-r08**: Validate that installing `print_ready` doesn't require unlisted prerequisites (starting_stock contains `glyph_ready` and `runtime_ready`, but these are not explicitly linked to `print_ready` in the task)
- **dependency-cu04-cu04-r05**: Install required components directly when no dependencies are specified in the task
- **dependency-cu04-cu04-r15**: Confirm that installing `print_ready` doesn't require additional components beyond what's explicitly requested

## Execution Checklist
1. **Inspect Available Outputs**: 
   - Confirm `print_ready` is not in `available_outputs`
   - Verify `glyph_ready` and `runtime_ready` are already present from starting_stock

2. **Install Print Component**: 
   - Execute `install_print` to produce `print_ready`
   - This uses 1 work unit from the remaining 11

3. **Submit Installation**: 
   - Use `submit_installation` when `print_ready` appears in `available_outputs`
   - This completes the work order with the required output

## Cautions
- Assumes no hidden dependencies for `print_ready` that might require additional components
- If `print_ready` installation fails due to missing prerequisites, the image will be voided
- Verify `available_outputs` after each action to avoid redundant installations
- The single work unit used for `install_print` leaves 10 units remaining for potential troubleshooting

Current observations and environment feedback always override this skill.
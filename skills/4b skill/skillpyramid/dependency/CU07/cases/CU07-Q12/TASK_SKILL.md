# Preview and Print Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Achieve the target of delivering a workstation with Preview and Print components ready for use by verifying their availability and submitting the installation.

## Possible Strategies
1. Confirm that `preview_ready` and `print_ready` are already present in the starting_stock.
2. Use the `inspect` tool to validate the current state of available_outputs.
3. Submit the installation once all required outputs are confirmed as ready.

## Retrieved Lessons
- Use `inspect` to validate the current state of the workstation.
- Submit the installation only when all required outputs (`preview_ready` and `print_ready`) are confirmed as ready.
- No installations are needed as the required outputs are already present in the starting_stock.

## Execution Checklist
1. **Inspect the current state**: Use the `inspect` tool to verify that `preview_ready` and `print_ready` are available in the available_outputs list.
2. **Submit the installation**: Call `submit_installation` to end the work order once both required outputs are confirmed as ready.

## Cautions
- **No installations required**: Since `preview_ready` and `print_ready` are already in the starting_stock, no additional installations are needed.
- **Avoid redundant actions**: Do not attempt to install components that are already ready, as this will void the image and end the order.
- **Submit only when ready**: Ensure both `preview_ready` and `print_ready` are confirmed before calling `submit_installation`.

Current observations and environment feedback always override this skill.
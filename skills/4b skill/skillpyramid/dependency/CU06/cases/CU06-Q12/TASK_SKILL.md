# Submit When Required Outputs Are Ready

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the work order by submitting the workstation when the required outputs (preview_ready and print_ready) are already available in the starting stock.

## Possible Strategies
1. **Verify Readiness**: Confirm that the required outputs (preview_ready and print_ready) are explicitly present in available_outputs.
2. **Submit Immediately**: If both outputs are confirmed, submit the work order without additional installations.

## Retrieved Lessons
- **Readiness Check**: Follow the principle of verifying component readiness before submission (from "ordered-component-installation-for-output").
- **Prerequisite Validation**: Ensure no missing prerequisites exist for the required outputs (from "dependency-cu06-cu06-r11").

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm that `preview_ready` and `print_ready` are present in `available_outputs`.
2. **Submit Installation**: If both outputs are confirmed, execute `submit_installation` to end the work order.

## Cautions
- **No Installations Required**: Do not attempt to install any components if they are already ready, as this voids the image.
- **Submit Only When Ready**: Ensure submission occurs only when all requested outputs (`preview_ready` and `print_ready`) are explicitly confirmed in `available_outputs`.
- **Environment Feedback**: Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.
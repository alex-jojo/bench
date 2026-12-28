# Preview and Print Ready Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the work order by submitting the workstation when Preview and Print components are already ready, as specified in the starting stock.

## Possible Strategies
- Verify that `preview_ready` and `print_ready` are already present in `available_outputs`
- Use `submit_installation` to finalize the work order immediately

## Retrieved Lessons
- **submit_installation**: Directly submit the work order when all required outputs are ready
- **component-installation-pattern-with-dependency-chains**: Avoid installing already ready components to prevent image voiding

## Execution Checklist
1. Inspect current `available_outputs` to confirm `preview_ready` and `print_ready` are present
2. Verify no additional installations are needed (no missing prerequisites or components)
3. Execute `submit_installation` to end the work order

## Cautions
- Do not attempt to install already ready components (e.g., `preview_ready`, `print_ready`) as this voids the image
- Ensure no work units are wasted on unnecessary installations
- Submit only when both required outputs are definitively ready

Current observations and environment feedback always override this skill.
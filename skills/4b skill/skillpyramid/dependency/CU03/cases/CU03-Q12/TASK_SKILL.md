# Submit Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit the workstation once Preview and Print components are confirmed ready, leveraging pre-installed outputs from the starting stock.

## Possible Strategies
- Confirm preview_ready and print_ready are already in available_outputs
- Use submit_installation to finalize the work order immediately

## Retrieved Lessons
- **submit_installation**: Submits the work image for requested outputs and ends the order
- **dependency-cu03-cu03-r11**: Validates that required outputs are already present before submission

## Execution Checklist
1. Inspect available_outputs to confirm preview_ready and print_ready are present
2. Verify no missing prerequisites for required outputs
3. Execute `submit_installation` to finalize the work order

## Cautions
- Do not attempt any installations as required outputs are already ready
- Avoid invalid actions that could void the order (e.g., installing unnecessary components)
- Current observations override any pre-defined installation sequences

Current observations and environment feedback always override this skill.
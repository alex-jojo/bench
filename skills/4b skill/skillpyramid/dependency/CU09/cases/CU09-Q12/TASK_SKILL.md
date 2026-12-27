# Confirm Preview and Print Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that the required outputs (preview_ready and print_ready) are already present in the workstation's starting stock and submit the workstation without further installation.

## Possible Strategies
- Directly check the starting stock for the required outputs
- Submit the workstation immediately since both components are already ready

## Retrieved Lessons
- dependency-cu09-cu09-r13: Use standardized installation sequence for print_ready when required
- dependency-cu09-cu09-r19: Verify component readiness before submission

## Execution Checklist
1. Confirm that `preview_ready` and `print_ready` are present in available_outputs (already confirmed by starting_stock)
2. Submit the workstation using `submit_installation` since both required outputs are ready

## Cautions
- No installation is required as required outputs are already in starting_stock
- If components were missing, the skill would need to install them following dependency chains
- Always verify available_outputs before submission to avoid voiding the work order
# Deliver Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the work order by validating that Preview and Print components are ready and submitting the installation.

## Possible Strategies
- Check if `preview_ready` and `print_ready` are already in `available_outputs` (starting_stock includes both).
- Submit immediately if both outputs are confirmed as ready.

## Retrieved Lessons
- **sequential-component-installation-pattern**: Validate dependencies and submission conditions.
- **dependency-cu04-cu04-r13**: Confirm that `print_ready` is achieved through valid installations.

## Execution Checklist
1. **Inspect available_outputs** to verify `preview_ready` and `print_ready` are present.
2. **Submit installation** using `submit_installation` tool when both outputs are confirmed.

## Cautions
- Do not attempt installation if components are already ready, as it voids the image.
- Ensure submission occurs only when all required outputs are confirmed.
- If outputs are missing, install missing components in the correct order (per dependency rules).
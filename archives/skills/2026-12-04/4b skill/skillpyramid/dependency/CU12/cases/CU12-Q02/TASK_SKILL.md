# Install Export for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the required output of export_ready.

## Possible Strategies
Install the Export component directly since it is not present in the starting_stock and no prerequisites are mentioned in the task.

## Retrieved Lessons
- Check starting_stock for existing components before installation.
- Use install_export when export_ready is missing.
- Submit after installation.

## Execution Checklist
1. Inspect available outputs to confirm export_ready is not present.
2. Install the Export component using install_export.
3. Submit the work image once export_ready is ready.

## Cautions
- Installing a component already ready voids the image. Ensure export_ready is not in starting_stock before installation.
- Follow the installation sequence to avoid voiding the image.

Current observations and environment feedback always override this skill.
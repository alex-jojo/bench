# Install Export for Required Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the required output `export_ready`, leveraging pre-installed components and available resources.

## Possible Strategies
1. **Inspect the current state** to confirm `export_ready` is not already available.
2. **Install the Export component** if it is not ready, ensuring no prerequisites are missing.
3. **Submit the work order** once `export_ready` is confirmed.

## Retrieved Lessons
- **Sequential Component Installation Framework**: Install components in a prerequisite-driven order to avoid voiding the image.
- **Component Readiness Check**: Verify components are not already ready before installation to prevent irreversible failures.

## Execution Checklist
1. **Inspect** the available outputs and resources to confirm `export_ready` is not already present.
2. **Install Export** using `install_export` if `export_ready` is not in `available_outputs`.
3. **Submit** the work order with `submit_installation` once `export_ready` is confirmed.

## Cautions
- **Avoid installing already ready components** to prevent voiding the image.
- **Check work units** before installation to ensure sufficient resources.
- **Do not install components with missing prerequisites**, as this voids the image and ends the order.
- **Submit only when all requested outputs are ready** to complete the work order successfully.

Current observations and environment feedback always override this skill.
# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation to achieve the required outputs (export_ready, preview_ready, print_ready) with minimal calls, leveraging pre-existing Export readiness.

## Possible Strategies
1. **Inspect current state** to confirm available outputs and resource availability.
2. **Install missing components** (Preview and Print) if not already ready.
3. **Submit** when all required outputs are confirmed.

## Retrieved Lessons
- **sequential-component-dependency-chain**: Install components in a validated order to avoid voiding the image.
- **dependency-cu05-cu05-r07**: Verify that prerequisites for required outputs are met through sequential installations.

## Execution Checklist
1. **Inspect** the current image to confirm available outputs and remaining resources.
   - Use `inspect` to verify `export_ready` is already present and check for `preview_ready`/`print_ready`.
2. **Install Preview** if `preview_ready` is not in `available_outputs`.
   - Use `install_preview` if the component is not already ready.
3. **Install Print** if `print_ready` is not in `available_outputs`.
   - Use `install_print` if the component is not already ready.
4. **Submit** the work image when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in `available_outputs`.
   - Use `submit_installation` to finalize the task.

## Cautions
- **Avoid reinstalling already-ready components** (e.g., `export_ready`) to prevent voiding the image.
- **Ensure work units are available** before attempting installations.
- **Do not install components with missing prerequisites** (e.g., `preview_ready` without required dependencies).
- **Submit only when all requested outputs are ready** to avoid invalid submissions.
- **Check environment feedback** to override any hardcoded steps.
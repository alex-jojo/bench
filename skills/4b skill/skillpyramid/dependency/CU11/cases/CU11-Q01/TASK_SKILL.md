# Install Export and Preview Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components in a validated sequence to achieve the required outputs, ensuring dependencies are met and resources are managed efficiently.

## Possible Strategies
1. **Validate Current State**: Check if `export_ready` and `preview_ready` are already available using `inspect`.
2. **Install Missing Components**: Install `install_export` and `install_preview` in sequence if they are not already ready.
3. **Submit When Ready**: Finalize the work order only after both `export_ready` and `preview_ready` are confirmed in `available_outputs`.

## Retrieved Lessons
- **Dependency Validation**: Ensure prerequisites are met before installation (e.g., `runtime_ready` for `install_export`).
- **Resource Management**: Use work units efficiently, as each installation consumes one unit.
- **Single-Use Installations**: Avoid reinstalling already-ready components to prevent image voiding.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to verify if `export_ready` and `preview_ready` are already present.
2. **Install Export**:
   - If `export_ready` is not present, execute `install_export` (consumes 1 work unit).
   - Confirm `export_ready` is added to `available_outputs`.
3. **Install Preview**:
   - If `preview_ready` is not present, execute `install_preview` (consumes 1 work unit).
   - Confirm `preview_ready` is added to `available_outputs`.
4. **Submit**:
   - Only submit when both `export_ready` and `preview_ready` are confirmed in `available_outputs`.
   - Use `submit_installation` to end the work order.

## Cautions
- **Dependency Failures**: Installing a component with missing prerequisites voids the image. Ensure all prerequisites (e.g., `runtime_ready`) are installed before `install_export`.
- **Resource Constraints**: Track work units to avoid exceeding the available 11 units.
- **Submission Timing**: Submit only when both required outputs are ready; premature submission is invalid.
- **Reusability**: Reuse already-installed components (e.g., `font_ready`, `runtime_ready`) to minimize installations.

Current observations and environment feedback always override this skill.
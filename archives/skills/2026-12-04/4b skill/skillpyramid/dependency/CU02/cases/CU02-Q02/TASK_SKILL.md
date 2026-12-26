# Install Export for Usage

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the required output `export_ready` and submit the work order when the component is successfully installed.

## Possible Strategies
1. **Inspect the current state** to confirm `export_ready` is not already present in the workstation.
2. **Install the Export component** using the dedicated `install_export` tool.
3. **Submit the work order** once `export_ready` is confirmed in the workstation state.

## Retrieved Lessons
- **installation-sequence-with-dependency-constraints**: Ensures components are installed in the correct order, though Export is a standalone component in this case.
- **dependency-cu02-cu02-r06**: Installs only the required component (Export) and submits immediately, aligning with the task's need for minimal calls.

## Execution Checklist
1. **Inspect** the workstation to verify `export_ready` is not already present in `available_outputs`.
2. **Install Export** using `install_export` if it is missing.
3. **Submit** the work order via `submit_installation` once `export_ready` is confirmed in the workstation state.

## Cautions
- Avoid installing components already present in the starting stock (e.g., `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`).
- Ensure no prerequisite dependencies are missing for the Export component. Although the tool description does not list dependencies, the single-use installation rule applies.
- Use resources efficiently to minimize calls, as work units are limited.
- If `export_ready` is already present, skip installation and submit immediately to avoid voiding the image.
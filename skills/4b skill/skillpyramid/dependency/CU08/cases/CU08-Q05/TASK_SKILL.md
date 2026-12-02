# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the required outputs, leveraging existing pre-installed components and adhering to installation rules.

## Possible Strategies
1. Inspect the current state to confirm Preview and Print are not already ready.
2. Install Preview and Print components in sequence, ensuring no prerequisites are missing.
3. Submit the workstation once both components are ready.

## Retrieved Lessons
- **Sequential Installation**: Follow dependency-based order to avoid voiding the image (sequential-component-installation-framework).
- **Starting Stock Check**: Confirm pre-installed components (font_ready, glyph_ready, runtime_ready) are available (dependency-cu08-cu08-r19).
- **Required Output Validation**: Ensure Preview and Print are the only components installed (dependency-cu08-cu08-r16).

## Execution Checklist
1. **Inspect** the current state to verify `preview_ready` and `print_ready` are not already available.
2. **Install Preview** using `install_preview` if not already ready.
3. **Install Print** using `install_print` if not already ready.
4. **Submit** the workstation via `submit_installation` when both `preview_ready` and `print_ready` are confirmed.

## Cautions
- Avoid installing components already ready to prevent image voiding.
- Ensure sufficient work units (11 available) for installations.
- Do not install unnecessary components beyond Preview and Print.
- Submit only when both required outputs are confirmed as ready.

Current observations and environment feedback always override this skill.
# Export Installation Requirement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the target output `export_ready` when it is not already present in the workstation's starting stock.

## Possible Strategies
Install the Export component directly since it is the only required output and no prerequisites are needed. Confirm that `export_ready` is not already in the starting stock before proceeding.

## Retrieved Lessons
- **component-installation-with-dependency-chains**: Direct installation is valid when no dependencies exist.
- **dependency-cu02-cu02-r03**: Confirm that `export_ready` is not already present in the starting stock.

## Execution Checklist
1. **Inspect** the available_outputs to confirm `export_ready` is not already present in the starting stock.
2. **Install Export** using the `install_export` tool to produce `export_ready`.
3. **Submit** the installation using `submit_installation` once `export_ready` is confirmed in `available_outputs`.

## Cautions
- Avoid installing components already in the starting stock (e.g., `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`).
- Ensure no prerequisites are missing for `export_ready` (none required in this case).
- Submit only when `export_ready` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.
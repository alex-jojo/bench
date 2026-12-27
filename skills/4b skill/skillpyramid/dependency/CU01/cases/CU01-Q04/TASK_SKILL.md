# Install Print for Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` when other components (glyph_ready, raster_ready, runtime_ready) are already present.

## Possible Strategies
1. **Inspect** current outputs to confirm `print_ready` is missing.
2. **Install** the `print` component using the dedicated `install_print` tool.
3. **Submit** once `print_ready` is confirmed.

## Retrieved Lessons
- **dependency-cu01-cu01-r13**: Use sequential installation patterns for `print_ready` when prerequisites are missing.
- **dependency-cu01-cu01-r05**: Verify component dependencies before installation to avoid voiding the image.

## Execution Checklist
1. **Inspect** the available outputs to confirm `print_ready` is not already present.
2. **Install** the `install_print` tool to produce `print_ready`.
3. **Submit** the installation once `print_ready` is confirmed in `available_outputs`.

## Cautions
- Avoid installing a component that is already ready to prevent voiding the image.
- Ensure no prerequisites are missing before installation. The starting stock already includes `runtime_ready`, `glyph_ready`, and `raster_ready`, which are prerequisites for `print_ready`.
- Submit only when `print_ready` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.
# Install Print for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` by following a sequential installation pattern that ensures all prerequisites are met.

## Possible Strategies
1. **Inspect** the current available outputs to identify installed components.
2. **Install** missing components in the required sequence (font, text, raster, print) to meet dependencies for `print_ready`.
3. **Submit** the work image once `print_ready` is confirmed.

## Retrieved Lessons
- **installation-sequence-pattern**: Ensures components are installed in the correct order with dependency validation.
- **sequential-component-installation-with-dependency-checks**: Validates prerequisites before installation steps.

## Execution Checklist
1. **[inspect]** Check available_outputs to confirm installed components (glyph_ready, runtime_ready are already present).
2. **[install_font]** Install Font component if not already ready.
3. **[install_text]** Install Text component if not already ready.
4. **[install_raster]** Install Raster component if not already ready.
5. **[install_print]** Install Print component to achieve `print_ready`.
6. **[submit_installation]** Submit the work image when `print_ready` is confirmed in available_outputs.

## Cautions
- Ensure no prerequisites are missing before installing each component. Missing prerequisites void the image.
- Only install components that are missing and required for `print_ready`.
- Submit only when all target outputs (print_ready) are confirmed as ready.
- Use work units efficiently to minimize calls.
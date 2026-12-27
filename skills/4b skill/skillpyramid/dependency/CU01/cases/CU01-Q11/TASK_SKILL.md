# Install Preview and Print for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the required outputs of `preview_ready` and `print_ready`, leveraging existing pre-installed components where applicable.

## Possible Strategies
1. **Inspect** the current state to confirm missing components.
2. Install `install_preview` if `preview_ready` is not already present.
3. Install `install_print` if `print_ready` is not already present.
4. Submit when both required outputs are confirmed.

## Retrieved Lessons
- **dependency-cu01-cu01-r13**: Use sequential installation patterns for `print_ready`, ensuring prerequisites (runtime, glyph, raster) are met.
- **dependency-cu01-cu01-r18**: Verify prerequisites before installing `screen_ready`, though this is not required here.
- **dependency-cu01-cu01-r20**: Avoid installing non-required components unless explicitly needed.

## Execution Checklist
1. **Inspect** available_outputs to confirm `preview_ready` and `print_ready` are not already present.
2. If `preview_ready` is not present, execute `install_preview`.
3. If `print_ready` is not present, execute `install_print`.
4. Verify both `preview_ready` and `print_ready` are present in `available_outputs`.
5. Execute `submit_installation` to finalize the work order.

## Cautions
- Only install components explicitly required for `preview_ready` and `print_ready`.
- Ensure prerequisites for `install_print` (runtime, glyph, raster) are already met, as they are in the starting_stock.
- Do not install additional components unless necessary for the required outputs.
- Submit only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.
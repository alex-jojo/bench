# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the workstation requirements, ensuring all required outputs are ready for submission.

## Possible Strategies
1. Verify that `export_ready` is already available from starting_stock.
2. Install `preview_ready` using the `install_preview` tool, ensuring prerequisites are met.
3. Install `print_ready` using the `install_print` tool, ensuring prerequisites are met.
4. Submit the completed workstation once all required outputs are available.

## Retrieved Lessons
- **install-runtime-glyph**: Runtime and glyph components are foundational for many workflows, but they are already present in starting_stock, so no additional installation is needed.
- **dependency-cu04-cu04-r11**: Preview installation requires runtime, glyph, screen, and preview components. However, since the task only requires preview_ready, screen_ready is not needed here.
- **dependency-cu04-cu04-r12**: Preview installation must verify all dependencies are met before proceeding. This skill ensures prerequisites are checked before installation.

## Execution Checklist
1. **Inspect available_outputs** to confirm `export_ready` is present (already in starting_stock).
2. **Install preview_ready** using `install_preview` tool. Ensure no missing prerequisites (runtime_ready and glyph_ready are already available).
3. **Install print_ready** using `install_print` tool. Ensure no missing prerequisites (runtime_ready is already available).
4. **Submit_installation** once all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in available_outputs.

## Cautions
- Do not install components already present in starting_stock (e.g., `export_ready`).
- Ensure prerequisites for `preview_ready` and `print_ready` are met before installation to avoid voiding the image.
- Verify all required outputs are present before submission to prevent order termination.
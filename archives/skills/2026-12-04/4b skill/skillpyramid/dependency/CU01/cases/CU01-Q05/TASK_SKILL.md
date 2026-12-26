# Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs, using existing components and available resources.

## Possible Strategies
1. Confirm that Preview and Print are not already ready.
2. Install Preview and Print directly, as their prerequisites (font_ready, glyph_ready, runtime_ready) are already met.
3. Submit the installation once both components are ready.

## Retrieved Lessons
- **dependency-cu01-cu01-r11**: Install foundational components via a shared sequence and then install `install_preview` to achieve `preview_ready`.
- **dependency-cu01-cu01-r15**: Delegate prerequisite component installation to a reusable core skill to achieve `raster_ready`.

## Execution Checklist
1. **Inspect** the current available outputs to confirm Preview and Print are not ready.
2. **Install Preview** using `install_preview` to produce `preview_ready`.
3. **Install Print** using `install_print` to produce `print_ready`.
4. **Submit** the installation using `submit_installation` once both components are ready.

## Cautions
- Ensure no prerequisites are missing; resource constraints may limit installations.
- Installing a component with missing prerequisites voids the image and ends the order.
- Submit only when both `preview_ready` and `print_ready` are present in available_outputs.
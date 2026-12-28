# Preview Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install missing dependencies (Layout, Screen) and the Preview component to achieve `preview_ready` with minimal calls.

## Possible Strategies
1. **Check Available Outputs**: Confirm which components are already installed.
2. **Install Prerequisites**: Install missing dependencies (Layout, Screen) before Preview.
3. **Install Preview**: Once prerequisites are met, install the Preview component.
4. **Submit**: Finalize the work order when `preview_ready` is achieved.

## Retrieved Lessons
- **dependency-cu10-cu10-r11**: Install Preview after all prerequisites (Runtime, Glyph, Font, Layout, Screen) are installed.
- **dependency-cu10-cu10-r15**: Use sequential installation pattern to ensure dependencies are met.

## Execution Checklist
1. **[inspect]**: Verify available outputs to confirm Layout and Screen are not installed.
2. **[install_layout]**: Install the Layout component if not already present.
3. **[install_screen]**: Install the Screen component if not already present.
4. **[install_preview]**: Install the Preview component to achieve `preview_ready`.
5. **[submit_installation]**: Submit the work image when `preview_ready` is confirmed.

## Cautions
- **Avoid installing already present components**: Installing components already in `available_outputs` voids the image.
- **Ensure prerequisites are met**: Missing prerequisites (e.g., Layout, Screen) void the image and end the order.
- **Single-use installation**: Installing a component twice voids the image.
- **Submit only when ready**: Submit only after all requested outputs (e.g., `preview_ready`) are confirmed.

Current observations and environment feedback always override this skill.
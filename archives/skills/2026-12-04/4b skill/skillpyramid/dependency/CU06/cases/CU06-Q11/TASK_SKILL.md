# Install Preview and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the required outputs, leveraging existing installed components and adhering to prerequisite rules.

## Possible Strategies
1. **Check Availability**: Use `inspect` to verify if `preview_ready` and `print_ready` are already available.
2. **Install Missing Components**: If either is missing, install them in the correct order, ensuring all prerequisites are met.
3. **Submit Upon Completion**: Once both components are ready, submit the installation.

## Retrieved Lessons
- **prerequisite-installation-sequence**: Ensures all required components (runtime, glyph, font, text, layout, pdf) are installed in order.
- **dependency-cu06-cu06-r14**: Print requires `layout_ready` to be installed first.

## Execution Checklist
1. **Inspect Current State**: 
   - Use `inspect` to confirm available outputs and remaining resources.
   - Verify if `preview_ready` and `print_ready` are already present.
2. **Install Preview**:
   - If `preview_ready` is not present, install it using `install_preview`.
   - Ensure `layout_ready` is already installed (as per starting_stock).
3. **Install Print**:
   - If `print_ready` is not present, install it using `install_print`.
   - Confirm `layout_ready` is installed and no other prerequisites are missing.
4. **Submit**:
   - Once both `preview_ready` and `print_ready` are confirmed, use `submit_installation`.

## Cautions
- **Prerequisite Check**: Ensure `layout_ready` is installed before attempting to install `print_ready`.
- **Single-Use Rule**: Installing a component that is already ready voids the image. Avoid reinstalling already ready components.
- **Order Dependency**: Follow the prerequisite sequence to avoid installation failures.
- **Resource Management**: Track work units to ensure sufficient resources for installations.

Current observations and environment feedback always override this skill.
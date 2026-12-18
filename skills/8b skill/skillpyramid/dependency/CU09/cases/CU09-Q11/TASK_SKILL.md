# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the workstation requirements, leveraging existing prerequisites from starting_stock.

## Possible Strategies
1. Validate that all prerequisites for Preview and Print are already present in starting_stock
2. Install Preview and Print components sequentially
3. Submit the installation when both required outputs are ready

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to confirm all dependencies are present before installation (from dependency-cu09-cu09-r11)
- **Dependency Order**: Maintain installation order to avoid voiding the image (from dependency-cu09-cu09-r06)
- **Work Unit Management**: Monitor remaining work units during installation (from dependency-cu09-cu09-r06)

## Execution Checklist
1. **Inspect Available Outputs**: 
   - Confirm `font_ready`, `glyph_ready`, `text_ready`, `screen_ready`, and `runtime_ready` are present (prerequisites for Preview)
   - Verify no missing prerequisites for Print (no explicit dependencies listed)

2. **Install Preview**:
   - Execute `install_preview` to produce `preview_ready`

3. **Install Print**:
   - Execute `install_print` to produce `print_ready`

4. **Submit Installation**:
   - Use `submit_installation` when both `preview_ready` and `print_ready` are in `available_outputs`

## Cautions
- Installing components with missing prerequisites will void the image
- Work units are limited (11 available, 2 used for installations)
- Submission requires both required outputs to be present
- Do not install components out of dependency order
- Verify prerequisites before installation to avoid irreversible failures
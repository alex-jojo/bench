# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation with minimal calls while avoiding image voiding, using prerequisite validation to ensure dependencies are met.

## Possible Strategies
1. **Prerequisite Validation**: Use the shared prerequisite validation process to ensure all dependencies are met before installing components.
2. **Sequential Installation**: Install components in an order that avoids dependencies conflicts, leveraging existing outputs from starting_stock.
3. **Minimal Calls**: Prioritize essential installations and avoid redundant steps to minimize calls and work unit usage.

## Retrieved Lessons
- **prerequisite-validation-sequential-dependency-management**: Validate dependencies before installation to avoid voiding the image.
- **print-installation-prerequisite-check**: Verify dependencies for Print installation, which may require additional components not explicitly listed.
- **dependency-cu08-cu08-r11**: Check dependency chain for Preview installation, ensuring all prerequisites are met.
- **dependency-cu08-cu08-r01**: Validate prerequisites for Export installation, confirming runtime is already present.

## Execution Checklist
1. **Inspect** the current image to confirm available outputs and remaining resources. This step ensures no redundant installations are attempted and verifies that prerequisites are met.
2. **Install Export** using `install_export` if not already ready. Since `runtime_ready` is present in starting_stock, this installation should succeed.
3. **Install Preview** using `install_preview` if not already ready. The presence of `runtime_ready`, `glyph_ready`, and `font_ready` in starting_stock suggests this installation may succeed without additional prerequisites.
4. **Install Print** using `install_print` if not already ready. Given the history of failures due to missing prerequisites, this step requires careful validation. If `install_print` fails, it may indicate a missing dependency (e.g., `layout_ready` or `raster_ready`), which would need to be addressed before reattempting.
5. **Submit** using `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are explicitly listed in `available_outputs`.

## Cautions
- **Image Voiding**: Installing components with missing prerequisites will permanently void the image. Always validate dependencies before installation.
- **Work Unit Limitation**: With 11 work units available, prioritize essential installations and avoid redundant steps to ensure sufficient resources for all required components.
- **Dependency Ambiguity**: Some components (like `print_ready`) may have unlisted dependencies. If installation fails, inspect the image to identify and resolve missing prerequisites before retrying.
- **Starting Stock Utilization**: Do not reinstall components already present in starting_stock (e.g., `font_ready`, `glyph_ready`, `runtime_ready`) to avoid voiding the image.

Current observations and environment feedback always override this skill.
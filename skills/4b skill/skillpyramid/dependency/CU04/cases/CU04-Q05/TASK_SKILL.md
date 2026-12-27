# Install Preview and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the required outputs, ensuring no missing prerequisites and efficient use of work units.

## Possible Strategies
1. **Inspect the current state** to confirm Preview and Print are not ready.
2. **Install Preview** using the `install_preview` tool.
3. **Install Print** using the `install_print` tool.
4. **Submit** when both components are ready.

## Retrieved Lessons
- **Sequential Installation**: Install components in order to avoid missing prerequisites (sequential-component-installation-pattern).
- **Dependency Management**: Ensure all required components are already installed (sequential-component-installation).

## Execution Checklist
1. **Inspect** the current state to verify `preview_ready` and `print_ready` are not available.
2. **Install Preview** if not already ready:
   - Use `install_preview` tool.
   - Confirm `preview_ready` is added to available outputs.
3. **Install Print** if not already ready:
   - Use `install_print` tool.
   - Confirm `print_ready` is added to available outputs.
4. **Submit** the installation when both `preview_ready` and `print_ready` are confirmed.

## Cautions
- **Avoid Redundant Installations**: Do not install components already ready (e.g., `font_ready`, `glyph_ready`, `runtime_ready`).
- **Check Prerequisites**: Ensure all required components are installed before attempting to install Preview or Print.
- **Work Unit Management**: Use work units efficiently; install only necessary components.
- **Single-Use Rule**: Installing a component with missing prerequisites voids the image. Always verify prerequisites are met.

Current observations and environment feedback always override this skill.
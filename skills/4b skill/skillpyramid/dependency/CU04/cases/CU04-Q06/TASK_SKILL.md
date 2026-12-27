# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the required outputs, ensuring no redundant installations and efficient use of work units.

## Possible Strategies
Install the required components in any order, checking availability before installation. Submit only when all targets are confirmed as ready.

## Retrieved Lessons
- **Sequential Component Installation**: Install components in order to avoid voiding the image (sequential-component-installation-pattern).
- **Output Validation**: Ensure all required outputs are confirmed as ready before submission (dependency-cu04-cu04-r14).

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm `export_ready`, `preview_ready`, and `print_ready` are not already available.
2. **Install Missing Components**:
   - If `export_ready` is not present, execute `install_export`.
   - If `preview_ready` is not present, execute `install_preview`.
   - If `print_ready` is not present, execute `install_print`.
3. **Submit When Ready**: After all three components are confirmed as ready, execute `submit_installation`.

## Cautions
- Avoid installing components already ready to prevent voiding the image.
- Ensure work units are used efficiently; installation failures void the image.
- If `print_ready` fails, check for unlisted prerequisites (e.g., layout or runtime configurations) as per dependency-cu04-cu04-r14.
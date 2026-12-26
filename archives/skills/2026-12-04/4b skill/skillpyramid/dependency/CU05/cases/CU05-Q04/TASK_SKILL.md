# Install Print for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required `print_ready` output when other components are already available, ensuring minimal calls and adherence to single-use installation rules.

## Possible Strategies
1. **Inspect Current State**: Verify if `print_ready` is already available in `available_outputs`.
2. **Install Print**: If `print_ready` is not available, install the `Print` component using `install_print`.
3. **Submit**: Once `print_ready` is confirmed, submit the work order using `submit_installation`.

## Retrieved Lessons
- **Sequential Component Installation**: Ensure no unnecessary installations are performed to avoid voiding the image (sequential-component-installation-with-dependency-chains).
- **Resource Management**: Check available resources (work units, release candidates) before installation (dependency-cu05-cu05-r19).

## Execution Checklist
1. **Inspect Available Outputs**: 
   - Use `inspect` to confirm `print_ready` is not already in `available_outputs`.
   - The starting stock includes `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, and `text_ready`, but `print_ready` is not present.

2. **Install Print Component**: 
   - Execute `install_print` to produce `print_ready`.
   - This action is valid as `print_ready` is not already available and no prerequisites are missing (as per the tool's description).

3. **Submit Installation**: 
   - Use `submit_installation` once `print_ready` is confirmed in `available_outputs`.
   - This ensures compliance with the rule that submission occurs only when all requested outputs are ready.

## Cautions
- **No Redundant Installations**: Avoid installing unnecessary components (e.g., `export_ready`, `layout_ready`) as they may void the image if not required.
- **Single-Use Rule**: Installing a component already ready or with missing prerequisites voids the image. Confirm `print_ready` is not already available before installation.
- **Resource Constraints**: Ensure sufficient work units are available for installation. The starting resources include 11 work units, which should suffice for this single installation.

Current observations and environment feedback always override this skill.
# Print Installation Sequence Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Validate and execute the minimal installation sequence to achieve `print_ready` using existing dependencies (`glyph_ready`, `runtime_ready`) and avoid unnecessary installations.

## Possible Strategies
1. Confirm existing dependencies (`glyph_ready`, `runtime_ready`) are sufficient for `print_ready` installation.
2. Install `print_ready` directly if no additional prerequisites are required.
3. Submit immediately after achieving `print_ready` to minimize calls.

## Retrieved Lessons
- **Component Installation Dependency Validation and Ordering**: Ensures no irreversible failures by validating dependencies before installation.
- **Print Component Installation Dependencies**: Suggests `print_ready` may only require `runtime_ready` (already present) and avoids installing unneeded components.
- **Installation Sequence Optimization for Minimal Calls**: Prioritizes direct installation of target components when prerequisites are met.

## Execution Checklist
1. **Inspect** current `available_outputs` to confirm `glyph_ready` and `runtime_ready` are present (already confirmed in starting_stock).
2. **Install `print_ready`** directly using `install_print` if no additional prerequisites are required.
3. **Submit** via `submit_installation` once `print_ready` is confirmed in `available_outputs`.

## Cautions
- Avoid installing components with unmet prerequisites (e.g., `export_ready` without `layout_ready`).
- Do not assume dependencies not explicitly stated in tool definitions (e.g., `raster_ready` for `print_ready`).
- Ensure `print_ready` is confirmed in `available_outputs` before submission to avoid invalid action formats.

Current observations and environment feedback always override this skill.
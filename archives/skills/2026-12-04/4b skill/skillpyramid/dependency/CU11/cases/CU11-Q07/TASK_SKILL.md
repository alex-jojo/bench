# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve the required outputs `export_ready` and `print_ready` while adhering to dependency rules and resource constraints.

## Possible Strategies
1. **Validate Prerequisites**: Ensure all components required for `print_ready` (runtime, glyph, font, text, raster) are installed first.
2. **Install Components in Sequence**: Execute installations in a validated order, ensuring each step depends on prior installations.
3. **Submit When Ready**: Finalize the work order only after all required outputs are confirmed in `available_outputs`.

## Retrieved Lessons
- **Dependency-Driven Workflow**: Install components in a validated sequence, ensuring prerequisites are met before installation (dependency-driven-installation-workflow).
- **Print Prerequisites**: `print_ready` requires `runtime`, `glyph`, `font`, `text`, and `raster` (dependency-cu11-cu11-r13).
- **Single-Use Installations**: Reinstalling a component that is already ready voids the image (component-installation-sequence-with-dependency-validation).

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm no components are already ready.
2. **Install Runtime**: Use `install_runtime` to install the Runtime component.
3. **Install Glyph**: Use `install_glyph` to install the Glyph component.
4. **Install Font**: Use `install_font` to install the Font component.
5. **Install Text**: Use `install_text` to install the Text component.
6. **Install Raster**: Use `install_raster` to install the Raster component.
7. **Install Print**: Use `install_print` to install the Print component (prerequisites already met).
8. **Install Export**: Use `install_export` to install the Export component.
9. **Submit**: Use `submit_installation` when both `export_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Dependency Enforcement**: Ensure all prerequisites for `print_ready` are installed before attempting `install_print`.
- **Resource Management**: Use work units efficiently; each installation consumes one work unit.
- **Single-Use Rule**: Do not reinstall components that are already ready, as it voids the image.
- **Submission Condition**: Submit only when both `export_ready` and `print_ready` are explicitly present in `available_outputs`.

Current observations and environment feedback always override this skill.
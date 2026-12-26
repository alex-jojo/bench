# Preview and Print Installation Dependency Management

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation while managing dependencies to avoid image voiding, given that font, glyph, raster, runtime, screen, and text components are already present in the starting stock.

## Possible Strategies
1. **Inspect-first approach**: Validate current state to confirm no redundant installations and identify missing prerequisites for Preview and Print.
2. **Minimal installation sequence**: Install only Preview and Print components if prerequisites are met, leveraging existing starting_stock components.
3. **Immediate submission**: Submit as soon as both preview_ready and print_ready are confirmed in available_outputs to minimize work unit consumption.

## Retrieved Lessons
- **component-installation-dependency-management**: Avoid image voiding by ensuring no redundant installations and validating prerequisites via inspection before installing any component.
- **systematic-component-installation-dependency-management**: Use sequential validation to confirm component readiness, prioritizing inspection before installation.
- **dependency-cu05-cu05-r14**: Direct installation of Print is possible if prerequisites are met, bypassing unrelated components like Export.
- **dependency-cu05-cu05-r16**: Submit immediately when required_output is met to avoid unnecessary installations that risk voiding the image.

## Execution Checklist
1. **Inspect** the current `available_outputs` to confirm:
   - `preview_ready` is not already present
   - `print_ready` is not already present
   - No missing prerequisites for `install_preview` or `install_print` (validate via inspection)
2. **Install Preview** using `install_preview` if not already present in `available_outputs`.
3. **Install Print** using `install_print` if not already present in `available_outputs`.
4. **Submit** using `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **No speculative installations**: Never install Preview or Print without first validating their prerequisites via `inspect`.
- **Avoid redundant work**: Do not reinstall components already present in `starting_stock` (e.g., font, glyph, raster, runtime, screen, text).
- **Work unit efficiency**: Prioritize submission immediately after achieving required_output to avoid unnecessary installations that consume work units.
- **Dependency uncertainty**: If `install_preview` or `install_print` has unlisted prerequisites, inspect after each installation to confirm no hidden dependencies are unmet.

Current observations and environment feedback always override this skill.
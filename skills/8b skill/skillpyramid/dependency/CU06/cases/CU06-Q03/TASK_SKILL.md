# Print Installation Dependency Chain

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `print_ready` component by fulfilling its prerequisite dependencies in the correct sequence, ensuring all required components are available before installation.

## Possible Strategies
1. Verify existing components (`glyph_ready`, `runtime_ready`) from starting stock
2. Install missing prerequisites in sequence: font → text → layout → raster
3. Install `print_ready` after all dependencies are satisfied
4. Submit the completed installation

## Retrieved Lessons
- **dependency-cu06-cu06-r14**: Requires full dependency chain up to `layout_ready` before installing `print_ready`
- **dependency-cu06-cu06-r16**: Explicitly requires `raster_ready` as a prerequisite for `print_ready`
- **sequential-component-installation**: Provides standardized installation order for component dependencies

## Execution Checklist
1. **Inspect** current available_outputs to confirm `glyph_ready` and `runtime_ready` are present
2. **Install font_ready** if not available (prerequisite for text and layout)
3. **Install text_ready** if not available (prerequisite for layout)
4. **Install layout_ready** if not available (prerequisite for raster and print)
5. **Install raster_ready** if not available (explicit prerequisite for print)
6. **Install print_ready** only after all dependencies are confirmed
7. **Submit_installation** when `print_ready` is in available_outputs

## Cautions
- Installing `print_ready` without `raster_ready` will void the image
- Work unit exhaustion (11 units available) could block installation if too many components are needed
- Always verify `available_outputs` before installation attempts to avoid redundant work
- Do not skip dependency components even if they are not explicitly mentioned in the task instruction

Current observations and environment feedback always override this skill.
# Install Print for Required Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required `print_ready` output, ensuring all prerequisites are met and submission is valid.

## Possible Strategies
1. **Inspect available outputs** to check if `print_ready` is already present.
2. **Install missing components** required for `print_ready` (e.g., `font_ready`, `text_ready`, `layout_ready`, `raster_ready`).
3. **Install the Print component** if not already ready.
4. **Submit** when all required outputs are confirmed.

## Retrieved Lessons
- **sequential-component-installation-with-dependency-chains**: Install components in order to satisfy dependencies.
- **dependency-cu10-cu10-r14**: Ensure all prerequisites for `print_ready` are met to avoid failures.
- **dependency-cu10-cu10-r09**: Follow component sequences for related outputs (e.g., `font`, `text`, `raster`).

## Execution Checklist
1. **Inspect** the current state to check available outputs and remaining resources.
2. **Install** `font_ready` if not already present.
3. **Install** `text_ready` if not already present.
4. **Install** `layout_ready` if not already present.
5. **Install** `raster_ready` if not already present.
6. **Install** `print_ready` if not already present.
7. **Submit** when `print_ready` is confirmed in `available_outputs`.

## Cautions
- Ensure no prerequisites are missing before installing `print_ready`.
- Check work units and release candidates before installation.
- If `print_ready` fails, verify missing prerequisites (e.g., `font_ready`, `text_ready`, `layout_ready`, `raster_ready`).
- Submit only when all requested outputs are explicitly ready.
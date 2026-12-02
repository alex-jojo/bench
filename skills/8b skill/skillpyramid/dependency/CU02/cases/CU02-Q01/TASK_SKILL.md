# Install Export and Preview Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to meet the target output requirements, ensuring all dependencies are resolved before submission.

## Possible Strategies
1. **Verify Starting Stock**: Confirm the supplied image contains `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` as prerequisites.
2. **Install Required Components**: Install `layout` and `screen` to satisfy dependencies for `preview_ready`, then install `preview` and `export`.
3. **Submit Installation**: Finalize the work order once both `export_ready` and `preview_ready` are confirmed.

## Retrieved Lessons
- **Sequential Dependencies**: From `dependency-cu02-cu02-r11`, `preview_ready` requires `layout` and `screen` to be installed before `preview`.
- **Independent Installations**: From `dependency-cu02-cu02-r03`, non-dependent components like `export` can be installed directly if prerequisites are met.
- **Single-Use Constraint**: From `sequential-dependency-chain`, installing a component that is already ready voids the image, so checks are critical.

## Execution Checklist
1. **Inspect Initial State**: Use `inspect` to confirm `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are present in `available_outputs`.
2. **Install Layout**: Execute `install_layout` to produce `layout_ready` (consumes 1 work unit).
3. **Install Screen**: Execute `install_screen` to produce `screen_ready` (consumes 1 work unit).
4. **Install Preview**: Execute `install_preview` to produce `preview_ready` (consumes 1 work unit).
5. **Install Export**: Execute `install_export` to produce `export_ready` (consumes 1 work unit).
6. **Submit Installation**: Use `submit_installation` only when both `export_ready` and `preview_ready` are in `available_outputs`.

## Cautions
- **Work Unit Limits**: Ensure sufficient work units (11 available) for all installation steps. Each step consumes 1 unit.
- **Dependency Validation**: Verify `layout_ready` and `screen_ready` are present before installing `preview`.
- **No Duplicate Installations**: Avoid reinstalling components already in `available_outputs` to prevent image voiding.
- **Submission Timing**: Submit only when both required outputs are confirmed; premature submission fails the task.

Current observations and environment feedback always override this skill.
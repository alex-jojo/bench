# Print Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) with all required dependencies and submit the completed workstation.

## Possible Strategies
1. Verify all prerequisites for `print_ready` are present in `available_outputs`
2. Install the `print_ready` component using `install_print`
3. Submit the work order with `print_ready` when all requirements are met

## Retrieved Lessons
- **Dependency Validation**: Always inspect available outputs before installation to avoid voiding the image (from dependency-cu10-cu10-r18)
- **Prerequisite Order**: `print_ready` requires `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, and `text_ready` to be installed first (from dependency-cu10-cu10-r13 and dependency-cu10-cu10-r14)
- **Single-Use Constraint**: Installing with missing prerequisites will permanently void the image (from dependency-cu10-cu10-r14)

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm `available_outputs` contains `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, and `text_ready` (already present in starting_stock)
2. **Install Print Component**: Execute `install_print` to produce `print_ready`
3. **Submit Work Order**: Use `submit_installation` to finalize the order when `print_ready` is available

## Cautions
- Installing `print_ready` with missing dependencies will void the image (confirmed by dependency-cu10-cu10-r14)
- Ensure remaining work units (11) are sufficient for installation and submission
- Verify starting_stock components match required dependencies (font, glyph, raster, runtime, text)
- Do not install additional components unless required by the target output
- The order of installation must follow prerequisite dependencies to avoid irreversible failures

Current observations and environment feedback always override this skill.
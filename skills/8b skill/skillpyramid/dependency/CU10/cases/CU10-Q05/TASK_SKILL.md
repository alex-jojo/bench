# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to achieve `preview_ready` and `print_ready` outputs, given that `font_ready`, `glyph_ready`, and `runtime_ready` are already available.

## Possible Strategies
1. Confirm `runtime_ready` is available (already in starting_stock)
2. Install `preview_ready` using `install_preview` (requires `runtime_ready`)
3. Install `print_ready` using `install_print` (requires `preview_ready` and `runtime_ready`)
4. Submit installation when both required outputs are complete

## Retrieved Lessons
- **Runtime Dependency**: `preview_ready` and `print_ready` require `runtime_ready` (already available)
- **Sequential Installation**: `print_ready` depends on `preview_ready` (from dependency-cu10-cu10-r14)
- **Prerequisite Checks**: Verify no missing dependencies before installation (from dependency-cu10-cu10-r12)

## Execution Checklist
1. **Verify Runtime Availability**: Confirm `runtime_ready` is in `available_outputs` (already present from starting_stock)
2. **Install Preview**: Execute `install_preview` to produce `preview_ready`
3. **Install Print**: Execute `install_print` to produce `print_ready` (requires `preview_ready` from previous step)
4. **Submit Installation**: Call `submit_installation` when both `preview_ready` and `print_ready` are in `available_outputs`

## Cautions
- **Prerequisite Failure**: Installing `print_ready` without `preview_ready` will void the image
- **Resource Limits**: 11 work_units available - 2 units will be consumed by installations
- **Order Sensitivity**: Must install `preview_ready` before `print_ready` to satisfy dependencies
- **No Extra Components**: Do not install unnecessary components like `layout` or `raster` unless required

Current observations and environment feedback always override this skill.
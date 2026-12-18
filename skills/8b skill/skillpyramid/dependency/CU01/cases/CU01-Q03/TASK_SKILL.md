# Install Print Ready Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` and submit the workstation for completion.

## Possible Strategies
1. Confirm `glyph_ready` and `runtime_ready` are present from starting_stock.
2. Install `print_ready` using `install_print` directly, as it is the sole required output.
3. Submit the installation once `print_ready` is confirmed.

## Retrieved Lessons
- **dependency-cu01-cu01-r14**: Install `print_ready` directly to avoid unnecessary steps and resource waste.
- **dependency-cu01-cu01-r08**: Avoid installing unrelated components (e.g., `export_ready`, `preview_ready`) to prevent prerequisite failures.
- **dependency-cu01-cu01-r13**: While `print_ready` may depend on `runtime_ready` and `glyph_ready`, these are already available in starting_stock, making direct installation safe.

## Execution Checklist
1. **Inspect Initial State**: Use `inspect` to confirm `glyph_ready` and `runtime_ready` are present (starting_stock guarantees this).  
2. **Install Print Component**: Execute `install_print` to produce `print_ready`.  
3. **Submit Installation**: Call `submit_installation` once `print_ready` is confirmed in `available_outputs`.  

## Cautions
- **Prerequisite Risk**: Ensure no missing dependencies for `print_ready` (e.g., `raster_ready` from dependency-cu01-cu01-r13). However, since `raster_ready` is not in starting_stock and the task only requires `print_ready`, this risk is mitigated.  
- **Work Unit Efficiency**: Avoid installing unused components (e.g., `layout_ready`, `font_ready`) to preserve work units.  
- **Single-Use Constraint**: Installing `print_ready` after it is already ready will void the image. Always verify `print_ready` is missing before installation.  

Current observations and environment feedback always override this skill.
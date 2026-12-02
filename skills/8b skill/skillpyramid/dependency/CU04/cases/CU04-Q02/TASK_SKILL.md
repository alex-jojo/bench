# Export Readiness Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve `export_ready` output and submit the completed workstation, leveraging existing prerequisites from starting stock.

## Possible Strategies
1. **Verify Prerequisites**: Confirm `export_ready` is not already available in `available_outputs`.
2. **Install Export**: Use `install_export` to produce `export_ready`, as it is the sole required output.
3. **Submit Installation**: Finalize the order once `export_ready` is confirmed.

## Retrieved Lessons
- **Dependency Order**: While some trajectories install additional components before `export_ready`, this task only requires `export_ready`, so unnecessary steps are avoided (from `dependency-cu04-cu04-r01`).
- **Prerequisite Validation**: Ensure no missing dependencies for `install_export`. The starting stock includes `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, which may implicitly satisfy prerequisites (from `dependency-cu04-cu04-r08`).
- **Single-Use Constraint**: Avoid redundant installations; `export_ready` is not in starting_stock, so installation is safe (from `dependency-cu04-cu04-r15`).

## Execution Checklist
- **Step 1**: Use `inspect` to confirm `export_ready` is not in `available_outputs`.  
- **Step 2**: Execute `install_export` to produce `export_ready`.  
- **Step 3**: Use `submit_installation` to finalize the order once `export_ready` is confirmed in `available_outputs`.

## Cautions
- **Missing Prerequisites**: If `install_export` fails, verify if unlisted dependencies (e.g., `layout_ready`, `screen_ready`) are required, though the task does not specify them.  
- **Resource Limits**: Ensure sufficient work units (starting with 11, after `install_export` usage, 10 remain).  
- **Single-Use Risk**: Installing `export_ready` after it is already available would void the image, but this is not applicable here.  

Current observations and environment feedback always override this skill.
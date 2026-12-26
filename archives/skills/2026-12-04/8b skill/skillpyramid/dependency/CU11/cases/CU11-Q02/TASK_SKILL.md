# Install Export and Submit Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (`export_ready`) and submit the workstation once all prerequisites are satisfied, ensuring optimal use of work units and remaining calls.

## Possible Strategies
1. **Verify Runtime Readiness**: Confirm `runtime_ready` is available from the starting stock.
2. **Install Export Component**: Use `install_export` to produce `export_ready`.
3. **Submit Workstation**: Use `submit_installation` once `export_ready` is confirmed in `available_outputs`.

## Retrieved Lessons
- **Prerequisite Verification**: Ensure `runtime_ready` is present before proceeding (already in starting_stock).
- **Single-Use Constraint**: Avoid redundant installations or missing prerequisites to prevent image voiding.
- **Resource Management**: Track work units and remaining calls to avoid premature exhaustion.

## Execution Checklist
1. **Inspect Initial State**: Confirm `runtime_ready` is in `available_outputs` (from starting_stock).  
   - Use `inspect` to verify `available_outputs` includes `runtime_ready`.  
2. **Install Export**: Execute `install_export` to produce `export_ready`.  
   - This consumes 1 work unit (remaining: 10) and 1 call (remaining: 12).  
3. **Verify Export Readiness**: Inspect `available_outputs` to confirm `export_ready` is added.  
4. **Submit Installation**: Use `submit_installation` to finalize the order when `export_ready` is confirmed.  

## Cautions
- **No Redundant Installs**: Do not install `runtime_ready` again, as it is already present.  
- **Work Unit Limits**: Ensure sufficient work units (11 available) for installation steps.  
- **Submission Only When Ready**: Submit only after `export_ready` is confirmed in `available_outputs` to avoid invalid submissions.  
- **No Additional Components**: Avoid installing unrelated components (e.g., `font_ready`, `glyph_ready`) unless explicitly required by dependencies.  

Current observations and environment feedback always override this skill.
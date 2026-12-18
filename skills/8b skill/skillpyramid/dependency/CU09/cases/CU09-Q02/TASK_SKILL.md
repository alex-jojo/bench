# Export Installation with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `install_export` tool to produce `export_ready`, ensuring all prerequisites are validated to avoid irreversible failures.

## Possible Strategies
1. Validate prerequisites using `inspect` to confirm required components are available
2. Install `export_ready` via `install_export` if prerequisites are met
3. Submit the installation when all required outputs are ready

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to confirm `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are available before installing `export_ready` (as these are in starting_stock and required by dependency chains in retrieved skills).
- **Single-Use Installation**: Installing `export_ready` without prerequisites voids the image, so validation is mandatory.
- **Resource Management**: Monitor remaining work units (initially 11) and calls (13) to ensure sufficient capacity for installation and submission.

## Execution Checklist
1. **Check Prerequisites**:  
   - Use `inspect` to verify `available_outputs` includes `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` (already in starting_stock).  
   - If any are missing, void the image and end the order.  

2. **Install Export**:  
   - Execute `install_export` to produce `export_ready`.  
   - This consumes 1 work unit (remaining_work_units = 11 → 10).  

3. **Submit Installation**:  
   - Use `submit_installation` once `export_ready` is confirmed in `available_outputs`.  
   - This completes the work order.  

## Cautions
- **Prerequisite Failures**: Missing `font_ready`, `glyph_ready`, `runtime_ready`, or `text_ready` will void the image.  
- **Work Unit Limits**: Ensure at least 1 work unit remains for installation (initially 11, after installation: 10).  
- **Submission Timing**: Submit only after `export_ready` is confirmed in `available_outputs` to avoid invalid submissions.  

Current observations and environment feedback always override this skill.
# Print Installation with Dependency Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) as the required output while validating prerequisites and ensuring submission only when all outputs are available.

## Possible Strategies
1. **Inspect Initial State**: Verify available outputs and confirm `print_ready` is not already present.
2. **Install Print Component**: Execute `install_print` to produce `print_ready`.
3. **Validate Dependencies**: Ensure no missing prerequisites void the image (though no explicit dependencies are confirmed for `print_ready`).
4. **Submit Installation**: Call `submit_installation` once `print_ready` is confirmed in `available_outputs`.

## Retrieved Lessons
- **Direct Installation**: `install_print` directly produces `print_ready` (confirmed by trajectory). No explicit dependencies are required for `print_ready` based on evidence.
- **Prerequisite Checks**: While dependencies like `runtime_ready` exist for other components (e.g., `font_ready`), `print_ready` does not require them (per trajectory).
- **Resource Management**: Use `inspect` to confirm state before installation and avoid redundant steps.

## Execution Checklist
1. **Inspect State**:  
   - Use `inspect` to confirm `print_ready` is not in `available_outputs`.  
   - Verify `starting_stock` includes `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, `text_ready` (already provided).  

2. **Install Print**:  
   - Execute `install_print` to produce `print_ready`.  
   - Ensure work units (11 available) are sufficient for this single installation.  

3. **Validate Completion**:  
   - Confirm `print_ready` appears in `available_outputs` after installation.  
   - No additional components are required for submission (only `print_ready` is needed).  

4. **Submit Installation**:  
   - Call `submit_installation` once `print_ready` is confirmed.  
   - Ensure remaining calls (13) allow for submission.  

## Cautions
- **No Hidden Dependencies**: The trajectory shows `print_ready` succeeds without prerequisites, but avoid assumptions about indirect dependencies.  
- **Single-Use Constraint**: Installing `print` after `print_ready` is already available voids the image.  
- **Resource Limits**: Use 1 work unit for installation and 0 for submission.  
- **Submission Only When Ready**: Submit only when `print_ready` is explicitly in `available_outputs`.  

Current observations and environment feedback always override this skill.
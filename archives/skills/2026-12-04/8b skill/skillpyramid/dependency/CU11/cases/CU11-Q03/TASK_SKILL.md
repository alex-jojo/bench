# Install Print and Submit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` and submit the work order when all required outputs are ready.

## Possible Strategies
Install the `print_ready` component directly since `runtime_ready` is already available from the starting stock, then submit the installation.

## Retrieved Lessons
- **Prerequisite Verification**: `runtime_ready` is already present in starting_stock, eliminating the need to reinstall it (from `install-runtime`).
- **Direct Installation**: `print_ready` can be installed directly without additional dependencies (from `dependency-cu11-cu11-r13`).
- **Submission Rule**: Submit only when `print_ready` is confirmed in `available_outputs` (from `dependency-cu11-cu11-r13`).

## Execution Checklist
1. **Confirm Prerequisites**: Verify `runtime_ready` is in `available_outputs` (already satisfied by starting_stock).  
2. **Install Print**: Use `install_print` to install the Print component, producing `print_ready`.  
3. **Submit Installation**: Use `submit_installation` to finalize the work order once `print_ready` is confirmed.

## Cautions
- **No Redundant Steps**: Avoid reinstalling `runtime_ready` or other components not required for `print_ready`.  
- **Single-Use Constraint**: Installing `print_ready` when it is already present or with missing prerequisites voids the image.  
- **Resource Management**: Ensure work units (11 available) and remaining calls (13) are sufficient for installation and submission.  

Current observations and environment feedback always override this skill.
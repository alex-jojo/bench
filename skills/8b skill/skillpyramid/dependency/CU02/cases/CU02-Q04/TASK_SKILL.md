# Print Readiness Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the target output `print_ready` when no additional dependencies are specified, using existing components from the starting_stock.

## Possible Strategies
1. **Verify Prerequisites**: Confirm that `glyph_ready`, `raster_ready`, and `runtime_ready` are present in `available_outputs` using `inspect`.
2. **Direct Installation**: Install the `print_ready` component using `install_print` since no dependencies are explicitly required for this target output.
3. **Submission**: Finalize the work order by submitting the installation once `print_ready` is confirmed.

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to ensure all required components are available before proceeding (as seen in `sequential-dependency-chain`).
- **Target Prioritization**: Focus on the required output (`print_ready`) without installing unrelated components (as emphasized in `dependency-cu02-cu02-r16`).
- **Single-Use Constraint**: Avoid reinstalling components or skipping steps to prevent voiding the image (as outlined in `sequential-dependency-chain`).

## Execution Checklist
- **Step 1**: Use `inspect` to confirm `glyph_ready`, `raster_ready`, and `runtime_ready` are in `available_outputs`.  
- **Step 2**: Execute `install_print` to produce `print_ready`.  
- **Step 3**: Verify `print_ready` is in `available_outputs` after installation.  
- **Step 4**: Submit the installation using `submit_installation` when all required outputs are fulfilled.  

## Cautions
- **Hidden Dependencies**: Assume no unlisted prerequisites for `print_ready`; validate with `inspect` before installation.  
- **Work Unit Limits**: Ensure sufficient work units (11 available) for installation and submission.  
- **Irreversible Actions**: Avoid redundant installations or missing prerequisites to prevent voiding the image.  

Current observations and environment feedback always override this skill.
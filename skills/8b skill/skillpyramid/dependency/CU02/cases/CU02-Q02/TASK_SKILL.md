# Export Installation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (`export_ready`) as the final output after resolving all dependencies, ensuring all prerequisites are met before submission.

## Possible Strategies
1. **Dependency Verification**: Confirm `layout_ready` and `pdf_ready` are installed before `export_ready` based on observed dependency chains.
2. **Sequential Installation**: Install missing components in the order: `layout`, `pdf`, then `export` to satisfy prerequisites.
3. **Submission Validation**: Only submit when `export_ready` is confirmed and all dependencies are fulfilled.

## Retrieved Lessons
- **Dependency Order**: From `dependency-cu02-cu02-r01`, `export_ready` requires `pdf_ready`, which depends on `layout_ready`. These must be installed before `export`.
- **Single-Use Caution**: From `linear-dependency-resolution-framework`, installation is irreversible. Skipping steps voids the image.
- **Resource Management**: From `dependency-cu02-cu02-r16`, prioritize required outputs to avoid wasting work units.

## Execution Checklist
1. **Inspect Dependencies**: Use `inspect` to confirm `layout_ready` and `pdf_ready` are missing.  
2. **Install Layout**: Execute `install_layout` if `layout_ready` is not available.  
3. **Install PDF**: Execute `install_pdf` after `layout_ready` is confirmed.  
4. **Install Export**: Execute `install_export` after `pdf_ready` is confirmed.  
5. **Submit Installation**: Call `submit_installation` only when `export_ready` is in `available_outputs` and all prerequisites are met.  

## Cautions
- **Missing Prerequisites**: Installing `export_ready` without `pdf_ready` or `layout_ready` will fail and void the image.  
- **Work Unit Limits**: Ensure sufficient work units (starting at 11) for all installation steps.  
- **Submission Timing**: Submit only after all required outputs are complete to avoid premature termination.  

Current observations and environment feedback always override this skill.
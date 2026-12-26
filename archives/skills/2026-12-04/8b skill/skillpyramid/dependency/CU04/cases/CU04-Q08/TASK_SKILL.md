# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the target output requirements while managing work units and prerequisites.

## Possible Strategies
1. Verify that `export_ready` and `print_ready` are not already available in `available_outputs`.
2. Install the missing components using `install_export` and `install_print` tools.
3. Confirm both required outputs are available before submission.

## Retrieved Lessons
- **Prerequisite Validation** (from dependency-cu04-cu04-r08): Ensure no missing prerequisites for `install_export` or `install_print`. The starting stock includes `runtime_ready`, which may satisfy dependencies for these components.
- **Resource Management** (from dependency-cu04-cu04-r01): Use work units efficiently, as each installation costs 1 unit. With 11 available units, installing two components is feasible.
- **Submission Condition** (from dependency-cu04-cu04-r19): Submit only when both `export_ready` and `print_ready` are explicitly listed in `available_outputs`.

## Execution Checklist
1. **Inspect Initial State**: Use `inspect` to confirm `export_ready` and `print_ready` are not already in `available_outputs`.  
   - If either is present, skip installation for that component.  
   - If neither is present, proceed to install both.  

2. **Install Export Component**:  
   - Execute `install_export` if `export_ready` is missing.  
   - Verify `export_ready` is added to `available_outputs` after installation.  

3. **Install Print Component**:  
   - Execute `install_print` if `print_ready` is missing.  
   - Verify `print_ready` is added to `available_outputs` after installation.  

4. **Submit Installation**:  
   - Confirm both `export_ready` and `print_ready` are in `available_outputs`.  
   - Execute `submit_installation` to finalize the work order.  

## Cautions
- **Prerequisite Conflicts**: If `install_export` or `install_print` fails due to missing prerequisites (e.g., `screen_ready` or `raster_ready`), the image will be voided. Ensure all dependencies are met by the starting stock or install them first.  
- **Work Unit Limits**: Installing both components uses 2 of 11 available work units, leaving 9 for potential retries or additional steps.  
- **Submission Validation**: Submission fails if either `export_ready` or `print_ready` is missing. Always verify both outputs before finalizing.  

Current observations and environment feedback always override this skill.
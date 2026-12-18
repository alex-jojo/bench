# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the target output requirements when they are not already present in the starting stock.

## Possible Strategies
Install the Export and Print components in parallel since they have no explicit dependencies listed in the task instruction. Verify their absence first, then proceed with installation.

## Retrieved Lessons
- **Prerequisite Validation**: Ensure components are only installed if not already present (as per common_instructions). 
- **Independent Installations**: Reorder installations as independent legal installations may be reordered (from common_instructions).
- **Single-Use Constraint**: Avoid installing components that are already ready to prevent voiding the image (from common_instructions).

## Execution Checklist
1. **Verify Absence**: Use `inspect` to confirm `export_ready` and `print_ready` are not in `available_outputs`.  
2. **Install Export**: Execute `install_export` to produce `export_ready`.  
3. **Install Print**: Execute `install_print` to produce `print_ready`.  
4. **Submit**: Call `submit_installation` once both `export_ready` and `print_ready` are in `available_outputs`.  

## Cautions
- **Work Unit Availability**: 11 work units are available for 2 installations, ensuring no exhaustion risk.  
- **No Pre-Existing Components**: Starting stock does not include `export_ready` or `print_ready`, so installations are safe.  
- **Independent Reordering**: Installations can be reordered, but parallel execution is optimal.  
- **No Implicit Dependencies**: Task instruction does not list dependencies for `export_ready` or `print_ready`, so no prerequisite checks are required.  

Current observations and environment feedback always override this skill.
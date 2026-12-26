# Export and Print Installation Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install Export and Print components on a workstation when they are the only missing requirements, using minimal work units and calls.  

## Possible Strategies  
1. **Verify current state**: Confirm that `export_ready` and `print_ready` are not already present in `available_outputs`.  
2. **Install Export**: Use `install_export` to produce `export_ready`, ensuring no unmet prerequisites (e.g., `runtime_ready` is already present).  
3. **Install Print**: Use `install_print` to produce `print_ready`, assuming `export_ready` is now available (as inferred from dependency rules).  
4. **Submit**: Use `submit_installation` when both `export_ready` and `print_ready` are confirmed in `available_outputs`.  

## Retrieved Lessons  
- **component-installation-prerequisite-management**: Always inspect `available_outputs` and `remaining_resources` to identify missing prerequisites before installing components.  
- **dependency-cu09-cu09-r06**: Validate that `print_ready` has no unmet prerequisites (e.g., `export_ready` may be required, as inferred from failed attempts in prior trajectories).  
- **dependency-cu09-cu09-r16**: Avoid speculative installations; only install components directly required for the target output (`export_ready` and `print_ready`).  

## Execution Checklist  
1. **Inspect** the current `available_outputs` to confirm `export_ready` and `print_ready` are missing.  
2. **Install Export**: Execute `install_export` if `export_ready` is not already present (no prerequisites are unmet, as `runtime_ready` is in `starting_stock`).  
3. **Install Print**: Execute `install_print` if `print_ready` is not already present (assume `export_ready` is now available as a prerequisite).  
4. **Submit**: Confirm both `export_ready` and `print_ready` are in `available_outputs`, then execute `submit_installation`.  

## Cautions  
- **Prerequisite validation**: If `install_print` fails due to a missing prerequisite (e.g., `export_ready` not yet installed), retry after installing `export_ready`.  
- **Work unit conservation**: Avoid redundant installations (e.g., components already in `starting_stock`).  
- **Irreversible failures**: Installing a component with unmet prerequisites voids the image. Always inspect before installing.  

Current observations and environment feedback always override this skill.
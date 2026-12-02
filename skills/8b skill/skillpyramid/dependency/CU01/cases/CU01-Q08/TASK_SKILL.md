# Export and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `export_ready` and `print_ready` components to fulfill the target requirement of delivering the workstation with both components ready for use.

## Possible Strategies
1. Directly install `export_ready` and `print_ready` using their respective tools since prerequisites are already met from `starting_stock`.
2. Verify no missing dependencies before installation to avoid voiding the image.

## Retrieved Lessons
- **runtime-installation**: Confirmed `runtime_ready` is already in `starting_stock`, so no separate installation is needed.
- **dependency-cu01-cu01-r02**: `export_ready` requires `layout_ready` and `text_ready` (both present in `starting_stock`).
- **dependency-cu01-cu01-r14**: `print_ready` requires `runtime_ready` (already present), so direct installation is valid.

## Execution Checklist
1. **Verify prerequisites**: Confirm `layout_ready`, `text_ready`, and `runtime_ready` are in `available_outputs` via `inspect`.  
2. **Install Export**: Execute `install_export` to produce `export_ready`.  
3. **Install Print**: Execute `install_print` to produce `print_ready`.  
4. **Submit Installation**: Use `submit_installation` when both `export_ready` and `print_ready` are confirmed in `available_outputs`.  

## Cautions
- **No duplicate installations**: Avoid reinstalling `runtime_ready` as it is already in `starting_stock`.  
- **Prerequisite validation**: Always use `inspect` before installing components dependent on `runtime_ready`.  
- **Work unit management**: Ensure sufficient work units (11 available) for installation steps.  

Current observations and environment feedback always override this skill.
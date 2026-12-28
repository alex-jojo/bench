# Install Export and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve the required outputs `export_ready` and `print_ready`, ensuring compliance with installation rules and submission criteria.

## Possible Strategies
1. **Inspect** the current state to confirm no components are already ready.  
2. **Install Export** using `install_export` to produce `export_ready`.  
3. **Install Print** using `install_print` to produce `print_ready`.  
4. **Submit** the work order once both components are confirmed as ready.  

## Retrieved Lessons
- **install-single-component**: Install each component individually, ensuring no unnecessary dependencies.  
- **dependency-based-installation-sequence**: Apply sequential installation even for independent components to maintain order and compliance.  

## Execution Checklist
1. **Inspect** the work image to verify no components are already ready (`export_ready` or `print_ready`).  
2. **Install Export**: Use `install_export` to produce `export_ready`. Confirm `export_ready` is added to `available_outputs`.  
3. **Install Print**: Use `install_print` to produce `print_ready`. Confirm `print_ready` is added to `available_outputs`.  
4. **Submit**: Use `submit_installation` only when both `export_ready` and `print_ready` are confirmed in `available_outputs`.  

## Cautions
- **Prerequisite Check**: Ensure no missing prerequisites for either component (none required here).  
- **Work Units**: Verify sufficient work units remain before installation (11 available initially, 2 used for installations).  
- **Image Voiding**: Avoid installing components already ready or with missing prerequisites.  
- **Submission Rule**: Submit only when both required outputs are confirmed as ready.  

Current observations and environment feedback always override this skill.
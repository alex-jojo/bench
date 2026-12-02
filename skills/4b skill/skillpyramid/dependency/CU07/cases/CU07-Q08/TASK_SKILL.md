# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the required output of `export_ready` and `print_ready`, leveraging existing pre-installed components to minimize resource usage.

## Possible Strategies
1. **Inspect Current State**: Verify that `export_ready` and `print_ready` are not already present in the available outputs.  
2. **Install Missing Components**: Use the `install_export` and `install_print` tools to install the required components in sequence.  
3. **Submit Upon Completion**: Confirm both components are ready and submit the installation to finalize the work order.  

## Retrieved Lessons
- **Check Starting Stock**: Confirm `export_ready` and `print_ready` are not pre-installed (as per `dependency-cu07-cu07-r04`).  
- **Manage Work Units**: Allocate work units for installations (each installation consumes 1 work unit).  
- **Avoid Redundant Installations**: Do not install components already ready (as per `dependency-cu07-cu07-r09`).  

## Execution Checklist
1. **Inspect Available Outputs**:  
   - Use `inspect` to confirm `export_ready` and `print_ready` are not already present.  
2. **Install Export Component**:  
   - Execute `install_export` to produce `export_ready`.  
3. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`.  
4. **Submit Installation**:  
   - Use `submit_installation` only after both `export_ready` and `print_ready` are confirmed in `available_outputs`.  

## Cautions
- **Prerequisite Check**: Ensure no missing prerequisites exist for `install_export` or `install_print` (e.g., `runtime_ready` is already available).  
- **Work Unit Limit**: Do not exceed the available work units (11 initially, 9 remaining after two installations).  
- **Single-Use Rule**: Installing a component already ready voids the image; verify readiness before installation.  
- **Order Independence**: Install `install_export` and `install_print` in any order, as they are independent.  

Current observations and environment feedback always override this skill.
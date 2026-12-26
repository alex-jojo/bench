# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in sequence to achieve the required outputs `export_ready` and `print_ready`, leveraging existing pre-installed components to minimize work unit consumption.

## Possible Strategies
1. **Inspect current state** to confirm `export_ready` and `print_ready` are not already available.  
2. **Install `install_export`** first, as it is a standalone component with no explicit dependencies on other components (per available tools).  
3. **Install `install_print`** next, as it is also a standalone component.  
4. **Submit** once both outputs are confirmed ready.  

## Retrieved Lessons
- **component-installation-dependency-chain**: Install components in a sequence that avoids conflicts (no duplicates, no missing prerequisites).  
- **dependency-chain-execution-framework**: Ensure installations follow a dependency-driven order, even when components are independent.  

## Execution Checklist
1. **Inspect** the current image to verify `export_ready` and `print_ready` are not already present.  
2. **Install `install_export`** to produce `export_ready`.  
3. **Install `install_print`** to produce `print_ready`.  
4. **Submit** using `submit_installation` once both outputs are confirmed in `available_outputs`.  

## Cautions
- **Avoid installing already-ready components** (e.g., `runtime_ready` or `font_ready`) to prevent voiding the image.  
- **Ensure work units are available** before installing each component.  
- **Do not reorder installations** unless explicitly allowed by the rules (e.g., independent components like `export` and `print`).  
- **Submit only when both required outputs are ready** to avoid premature submission.  

Current observations and environment feedback always override this skill.
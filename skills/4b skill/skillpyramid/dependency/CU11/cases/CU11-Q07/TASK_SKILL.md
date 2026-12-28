# Export and Print Workstation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in a locked-image environment to achieve the required outputs `export_ready` and `print_ready` with minimal work unit consumption.

## Possible Strategies
Install the Export and Print components in any order, as no explicit dependencies are specified between them. Ensure each component is installed only once and verify readiness before submission.

## Retrieved Lessons
- **component-installation-dependency-sequence-management**: Follow dependency resolution and single-use installation constraints.
- **dependency-cu11-cu11-r17**: Install components in a validated sequence to achieve required outputs.

## Execution Checklist
1. **Install Export Component**  
   - Use `install_export` to produce `export_ready`.  
   - Confirm `export_ready` is added to `available_outputs`.

2. **Install Print Component**  
   - Use `install_print` to produce `print_ready`.  
   - Confirm `print_ready` is added to `available_outputs`.

3. **Submit Installation**  
   - Use `submit_installation` only when both `export_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- Installing redundant components or missing prerequisites voids the image.  
- Work units are limited to 11; each installation consumes one unit.  
- Submit only when both required outputs are ready.  
- If `export_ready` or `print_ready` is already present, avoid reinstalling to prevent voiding the image.  

Current observations and environment feedback always override this skill.
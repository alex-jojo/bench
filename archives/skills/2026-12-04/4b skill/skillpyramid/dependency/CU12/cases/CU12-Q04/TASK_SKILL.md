# Install Print for Usage

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output of `print_ready` when it is missing from the workstation.

## Possible Strategies
1. Confirm that `print_ready` is not already available in the current image.
2. Install the `print_ready` component using the dedicated `install_print` tool.
3. Submit the installation once `print_ready` is confirmed as available.

## Retrieved Lessons
- **dependency-cu12-cu12-r13**: Install components in sequence to achieve required outputs, ensuring no prerequisites are missing.
- **component-installation-dependency-chain**: Follow a dependency-driven sequence to avoid voiding the image.

## Execution Checklist
1. **Inspect the current state** to verify `print_ready` is not already available.  
   - Use `inspect` to confirm `print_ready` is missing from `available_outputs`.  
2. **Install the Print component** using `install_print` to produce `print_ready`.  
   - Ensure no prerequisites are missing (none required for `print_ready` per task context).  
3. **Submit the installation** via `submit_installation` once `print_ready` is confirmed as available.  

## Cautions
- Avoid installing components already present in `available_outputs` to prevent voiding the image.  
- Ensure sufficient work units are available for installation.  
- Submit only when all requested outputs (`print_ready`) are ready.  

Current observations and environment feedback always override this skill.
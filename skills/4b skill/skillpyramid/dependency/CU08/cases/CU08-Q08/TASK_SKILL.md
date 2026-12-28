# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve the required outputs `export_ready` and `print_ready` when they are not already available in the starting stock.

## Possible Strategies
1. **Inspect the current state** to confirm `export_ready` and `print_ready` are not already available.
2. **Install the Export component** using `install_export` if not already ready.
3. **Install the Print component** using `install_print` if not already ready.
4. **Submit the workstation** once both components are confirmed as ready.

## Retrieved Lessons
- **install-single-component**: Directly install components when no dependencies are implied.
- **dependency-based-installation-sequence**: Apply general installation order principles when no explicit dependencies are stated.

## Execution Checklist
1. **Inspect** the current image to verify `export_ready` and `print_ready` are not already available.
2. **Install Export** if not ready:  
   - Use `install_export` to produce `export_ready`.  
   - Confirm `export_ready` is added to `available_outputs`.
3. **Install Print** if not ready:  
   - Use `install_print` to produce `print_ready`.  
   - Confirm `print_ready` is added to `available_outputs`.
4. **Submit** the workstation using `submit_installation` only when both `export_ready` and `print_ready` are present in `available_outputs`.

## Cautions
- **Verify component states** before installation to avoid voiding the image by installing already-ready components.  
- **Install only missing components** to comply with the "install only missing components needed for required_output" rule.  
- **Use work units wisely** (11 available) to ensure both installations can proceed without exceeding resource limits.  
- **Submit only when both outputs are ready** to avoid invalid submissions.  

Current observations and environment feedback always override this skill.
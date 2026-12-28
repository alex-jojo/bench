# Install Preview and Print for Export

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs alongside the already-ready Export component, minimizing installation calls and work units.

## Possible Strategies
1. **Inspect Current State**: Verify that Preview and Print are not already ready using the `inspect` tool.  
2. **Install Missing Components**: Use `install_preview` and `install_print` sequentially if they are not already ready.  
3. **Submit Once Complete**: Use `submit_installation` after confirming all required outputs (`export_ready`, `preview_ready`, `print_ready`) are ready.

## Retrieved Lessons
- **install-single-component**: Install components independently when no dependencies are required.  
- **dependency-based-installation-sequence**: Follow the correct order if dependencies exist, but skip if no prerequisites are needed for Preview/Print.  

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm `preview_ready` and `print_ready` are not in `available_outputs`.  
2. **Install Preview**: If not ready, execute `install_preview` to produce `preview_ready`.  
3. **Install Print**: If not ready, execute `install_print` to produce `print_ready`.  
4. **Submit**: Use `submit_installation` only when all three outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed as ready in `available_outputs`.  

## Cautions
- **Avoid Redundant Installations**: Do not install components already marked as ready (e.g., `export_ready` is already present).  
- **Work Unit Management**: Ensure sufficient work units (at least 2) are available for installing Preview and Print.  
- **Single-Use Rule**: Installing a component with missing prerequisites voids the image. Confirm no dependencies are missing for Preview/Print.  
- **Order Flexibility**: Since Preview and Print have no stated dependencies, they can be installed in any order.  

Current observations and environment feedback always override this skill.
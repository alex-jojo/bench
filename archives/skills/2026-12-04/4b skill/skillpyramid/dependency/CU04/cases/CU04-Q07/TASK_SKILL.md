# Install Export and Print for Workstation Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in any order to achieve the required outputs for workstation delivery, ensuring compliance with single-use installation rules and resource constraints.

## Possible Strategies
1. Install Export component first, then Print component.  
2. Install Print component first, then Export component.  
3. Verify that no prerequisites are missing before installation.  

## Retrieved Lessons
- **Sequential Installation**: Install components in any order since no prerequisites are explicitly defined for Export or Print.  
- **Resource Management**: Track work units and remaining calls to avoid exceeding limits.  
- **Single-Use Rule**: Avoid reinstalling components already ready to prevent image voiding.  

## Execution Checklist
1. **Inspect Current State**: Confirm no ready components (as per starting_stock).  
2. **Install Export**: Use `install_export` to produce `export_ready`.  
3. **Install Print**: Use `install_print` to produce `print_ready`.  
4. **Validate Outputs**: Ensure both `export_ready` and `print_ready` are in `available_outputs`.  
5. **Submit Installation**: Use `submit_installation` to finalize the work order.  

## Cautions
- **Dependency Check**: If prerequisites for Export/Print are inferred (e.g., `runtime_ready`), install them first.  
- **Work Unit Management**: Monitor remaining work units to avoid failures during installation.  
- **Image Voiding**: Do not install components already ready (e.g., if `export_ready` is already present).  
- **Order Flexibility**: Install Export and Print in any order since no dependencies are explicitly defined.  

Current observations and environment feedback always override this skill.
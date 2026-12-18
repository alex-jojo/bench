# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the target requirement of having both `export_ready` and `print_ready` outputs available.

## Possible Strategies
Install the required components in sequence while monitoring resource usage, then submit when both target outputs are ready.

## Retrieved Lessons
- **Prerequisite Verification**: Always inspect available outputs before installing components to avoid missing prerequisites (as seen in `dependency-cu11-cu11-r02`).
- **Resource Management**: Track work units and calls to ensure sufficient resources for installation steps (as in `dependency-cu11-cu11-r17`).
- **Target-Focused Installation**: Prioritize installing only the required components (`export` and `print`) without unnecessary steps (as in `dependency-cu11-cu11-r13`).

## Execution Checklist
1. **Inspect Initial State**: Confirm no components are pre-installed using `inspect`.  
   - Ensure `available_outputs` is empty and `starting_stock` has no ready components.  
2. **Install Export**: Execute `install_export` to produce `export_ready`.  
   - Consumes 1 work unit and 1 call.  
3. **Install Print**: Execute `install_print` to produce `print_ready`.  
   - Consumes 1 work unit and 1 call.  
4. **Submit Installation**: Use `submit_installation` only when both `export_ready` and `print_ready` are in `available_outputs`.  
   - No work units or calls are consumed during submission.  

## Cautions
- **Avoid Redundant Installations**: Do not install components already in `available_outputs` to prevent voiding the image.  
- **Monitor Resources**: Ensure sufficient work units (minimum 2 required) and calls (minimum 2 required) before starting.  
- **Prerequisite Awareness**: While no explicit dependencies are required for `export` or `print` in this scenario, always verify `available_outputs` before installation to avoid missing hidden prerequisites.  

Current observations and environment feedback always override this skill.
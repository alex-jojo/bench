# Print Installation Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` and submit the work order when all required outputs are ready.

## Possible Strategies
1. Install the `print_ready` component using the `install_print` tool.
2. Submit the installation once `print_ready` is confirmed in `available_outputs`.

## Retrieved Lessons
- **Prerequisite Validation** (from dependency-cu04-cu04-r08): Ensure no missing prerequisites for `print_ready`. While no explicit dependencies are listed, the single-use rule requires confirmation that `print_ready` is not already available.
- **Installation Sequencing** (from dependency-cu04-cu04-r11): Install components in an order that avoids voiding the image. Since `print_ready` is the sole required output, direct installation is optimal.
- **Output Readiness Checks** (from dependency-cu04-cu04-r19): Submit only when `print_ready` is explicitly listed in `available_outputs`.

## Execution Checklist
1. **Inspect Available Outputs**: Confirm `print_ready` is not already in `available_outputs` (starting_stock does not include it).  
   - Use `inspect` to verify `print_ready` is absent.  
2. **Install Print Component**: Execute `install_print` to produce `print_ready`.  
   - Consumes 1 work unit (remaining: 10).  
3. **Submit Installation**: Use `submit_installation` once `print_ready` is confirmed in `available_outputs`.  
   - No work units consumed.  

## Cautions
- **Prerequisite Risks**: If `print_ready` depends on unlisted components (e.g., `layout_ready`), installation may fail. However, the task’s starting_stock does not include such dependencies.  
- **Work Unit Limits**: 11 units are available; installation uses 1, leaving 10 for potential retries or additional steps.  
- **Submission Validity**: Submission fails if `print_ready` is not explicitly in `available_outputs` after installation.  
- **Single-Use Constraint**: Installing `print_ready` again would void the image, but this is unnecessary as it is not already present.  

Current observations and environment feedback always override this skill.
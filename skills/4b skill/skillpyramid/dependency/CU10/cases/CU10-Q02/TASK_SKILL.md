# Install Export for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Ensure `export_ready` is achieved by installing the Export component if it is missing, then submit the work order to complete the task.

## Possible Strategies
1. **Inspect** the current available outputs to verify if `export_ready` is already present.
2. **Install Export** if it is not already ready, following the single-use installation rule.
3. **Submit** the work order once `export_ready` is confirmed.

## Retrieved Lessons
- **dependency-cu10-cu10-r01**: Install missing components directly in sequence to achieve `export_ready`.
- **dependency-cu10-cu10-r08**: Use standardized installation patterns to ensure dependency validation and correct order.

## Execution Checklist
1. **[inspect]**: Check available_outputs to confirm `export_ready` is not already present.  
   - Initial available_outputs: `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`.  
   - If `export_ready` is missing, proceed.  

2. **[install_export]**: Install the Export component.  
   - This action produces `export_ready`.  
   - Consumes 1 work unit and 1 release candidate.  

3. **[submit_installation]**: Submit the work order once `export_ready` is explicitly in available_outputs.  
   - Ensure no invalid actions (e.g., reinstalling already installed components) are executed.  

## Cautions
- **Do not install** components that are already ready (e.g., `font_ready`, `glyph_ready`).  
- **Check work units and release candidates** before installation to avoid voiding the image.  
- **Submit only when** all requested outputs (`export_ready`) are confirmed ready.  
- **Invalid actions** (e.g., installing with missing prerequisites) permanently void the image and end the order.  

Current observations and environment feedback always override this skill.
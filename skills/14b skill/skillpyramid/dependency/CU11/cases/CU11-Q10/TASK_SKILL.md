# Preview Installation Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install the Preview component (`preview_ready`) on a workstation when it is not already present in the starting stock, ensuring submission only after confirmation of readiness.  

## Possible Strategies  
1. **Inspect** the current image to verify if `preview_ready` is already in `available_outputs`.  
2. If `preview_ready` is missing, use `install_preview` to install it.  
3. Reinspect to confirm `preview_ready` is now available.  
4. Submit using `submit_installation` once the required output is confirmed.  

## Retrieved Lessons  
- **component-installation-prerequisite-management**: Ensures proper sequencing and validation when installing components. If dependencies exist for `preview_ready`, they must be confirmed via `inspect` before installation.  
- **dependency-cu11-cu11-r11**: Suggests that `preview_ready` may depend on components like `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, and `screen_ready`. However, this task’s starting stock lacks `screen_ready`, so its relevance is uncertain. Proceed with caution.  
- **component-installation-dependency-management**: Highlights the need to avoid installing components with unmet prerequisites, which risks voiding the image.  

## Execution Checklist  
1. **Check Starting Stock**: Confirm `preview_ready` is not in `starting_stock` (as per the task instruction).  
2. **Install Preview**: Execute `install_preview` to produce `preview_ready`.  
   - Ensure no work units are exhausted (11 available).  
   - Verify `preview_ready` is not already present to avoid voiding the image.  
3. **Confirm Readiness**: Use `inspect` to verify `preview_ready` appears in `available_outputs`.  
4. **Submit**: Execute `submit_installation` only when `preview_ready` is confirmed.  

## Cautions  
- **Hidden Dependencies**: The rules do not explicitly list prerequisites for `preview_ready`. If dependencies exist (e.g., `screen_ready`), installation may fail or void the image.  
- **Resource Constraints**: Each installation attempt consumes 1 work unit (11 available). Optimize calls by avoiding redundant steps.  
- **Submission Timing**: Submit only after `preview_ready` is explicitly confirmed in `available_outputs`. Premature submission risks invalidation.  

Current observations and environment feedback always override this skill.
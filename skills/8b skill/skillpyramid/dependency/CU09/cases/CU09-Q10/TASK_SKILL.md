# Preview Installation with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (`preview_ready`) with prerequisite validation, ensuring all dependencies are met before submission.

## Possible Strategies
1. Validate prerequisites for `preview_ready` using `inspect` to confirm missing components.
2. Install missing components in the required order to satisfy dependencies.
3. Submit the installation once `preview_ready` is achieved.

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to confirm all dependencies (e.g., `text_ready`, `screen_ready`) are present before installing `preview_ready`.
- **Component Order**: Install missing components sequentially to avoid voiding the image due to missing prerequisites.
- **Work Unit Management**: Each installation consumes one work unit, so prioritize critical dependencies first.

## Execution Checklist
1. **Check Available Outputs**:  
   - Use `inspect` to confirm `available_outputs` includes `runtime_ready`, `font_ready`, `glyph_ready`.  
   - Verify `text_ready` and `screen_ready` are missing (not in starting_stock).  

2. **Install Missing Dependencies**:  
   - Install `text_ready` via `install_text`.  
   - Install `screen_ready` via `install_screen`.  

3. **Install Preview Component**:  
   - Install `preview_ready` via `install_preview`.  

4. **Submit Installation**:  
   - Use `submit_installation` once `preview_ready` is confirmed in `available_outputs`.  

## Cautions
- **Missing Prerequisites**: Installing `preview_ready` without `text_ready` or `screen_ready` voids the image.  
- **Work Unit Limits**: Ensure sufficient work units (11 available) for installations.  
- **No Reuse**: Do not skip steps; each component must be installed exactly once.  

Current observations and environment feedback always override this skill.
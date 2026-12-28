# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs of `preview_ready` and `print_ready`, leveraging existing resources and adhering to installation constraints.

## Possible Strategies
1. **Inspect Current State**: Verify which components are already available (`font_ready`, `glyph_ready`, `runtime_ready`).  
2. **Install Missing Components**: Install `install_preview` and `install_print` in sequence, ensuring no prerequisites are missing.  
3. **Submit Upon Completion**: Confirm both `preview_ready` and `print_ready` are available before submitting the workstation.

## Retrieved Lessons
- **Check Starting Stock**: The initial state includes `font_ready`, `glyph_ready`, and `runtime_ready`, which are pre-installed.  
- **Single-Use Installation**: Avoid reinstalling already ready components to prevent voiding the image.  
- **Work Unit Management**: Use remaining work units (11) to install both `preview` and `print` components.  

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm `preview_ready` and `print_ready` are not yet available.  
2. **Install Preview**: Execute `install_preview` to produce `preview_ready`.  
3. **Install Print**: Execute `install_print` to produce `print_ready`.  
4. **Submit**: Use `submit_installation` once both outputs are confirmed as ready.  

## Cautions
- **Prerequisite Verification**: Ensure no hidden dependencies (e.g., `runtime_ready`) are missing before installing `print_ready`.  
- **Work Unit Sufficiency**: Only attempt installations if work units remain (11 available initially).  
- **Avoid Redundancy**: Do not reinstall already ready components (e.g., `runtime_ready`).  

Current observations and environment feedback always override this skill.
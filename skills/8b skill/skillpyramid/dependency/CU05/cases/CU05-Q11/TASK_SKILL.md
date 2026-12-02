# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the target output of having both `preview_ready` and `print_ready` available, while respecting prerequisite dependencies and resource constraints.

## Possible Strategies
1. Verify that `runtime_ready` is already available from the starting stock.
2. Install `layout_ready` as a prerequisite for `preview_ready` (confirmed by dependency-cu05-cu05-r12).
3. Install `preview_ready` and `print_ready` in parallel if dependencies are met.
4. Submit the work order once both required outputs are confirmed.

## Retrieved Lessons
- **Runtime Prerequisite**: `runtime_ready` is foundational for multiple components (dependency-cu05-cu05-r05).
- **Layout Dependency**: `preview_ready` requires `layout_ready` (dependency-cu05-cu05-r12).
- **Sequential Installation**: Components like `layout_ready` must be installed before dependent workflows (dependency-cu05-cu05-r08).

## Execution Checklist
1. **Inspect Initial State**:  
   - Confirm `runtime_ready` is in `available_outputs` (already present in starting_stock).  
   - Check for missing prerequisites (e.g., `layout_ready`).  

2. **Install Layout (if missing)**:  
   - Execute `install_layout` to produce `layout_ready`.  
   - Verify `layout_ready` appears in `available_outputs` after installation.  

3. **Install Preview**:  
   - Execute `install_preview` to produce `preview_ready`.  
   - Ensure `layout_ready` is present before installation to avoid voiding the image.  

4. **Install Print**:  
   - Execute `install_print` to produce `print_ready`.  
   - No explicit prerequisites listed, but confirm no conflicts with existing outputs.  

5. **Submit Installation**:  
   - Execute `submit_installation` once both `preview_ready` and `print_ready` are in `available_outputs`.  

## Cautions
- **Prerequisite Validation**: Installing `preview_ready` without `layout_ready` voids the image (dependency-cu05-cu05-r12).  
- **Resource Limits**: Each installation consumes 1 work unit (total 3 units for layout, preview, and print). Remaining work units: 11 → 8 after installation.  
- **No Redundant Installs**: Avoid reinstalling components already in `starting_stock` (e.g., `runtime_ready`).  
- **Order Sensitivity**: Legal installations can be reordered, but dependencies must be resolved before final steps.  

Current observations and environment feedback always override this skill.
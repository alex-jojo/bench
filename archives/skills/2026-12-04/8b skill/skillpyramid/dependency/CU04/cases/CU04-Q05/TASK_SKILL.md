# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the workstation delivery requirements while respecting prerequisites and resource constraints.

## Possible Strategies
1. **Install Prerequisites First**: Install `screen_ready` and `layout_ready` as prerequisites for `preview_ready` based on dependency rules.
2. **Sequential Installation**: Follow the order `screen_ready` → `layout_ready` → `preview_ready` → `print_ready` to ensure all dependencies are met.
3. **Resource Management**: Use remaining work units efficiently, as each installation attempt costs one unit.

## Retrieved Lessons
- **Preview Prerequisite**: `preview_ready` requires `layout_ready` (dependency-cu04-cu04-r12).
- **Component Order**: `screen_ready` and `layout_ready` must be installed before `preview_ready` (dependency-cu04-cu04-r11).
- **Single-Use Rule**: Avoid redundant installations to prevent voiding the image (dependency-cu04-cu04-r08).

## Execution Checklist
1. **Check Starting Stock**: Confirm `font_ready`, `glyph_ready`, and `runtime_ready` are already present.  
2. **Install screen_ready**:  
   - Action: `install_screen`  
   - Verify: `screen_ready` is added to `available_outputs`.  
3. **Install layout_ready**:  
   - Action: `install_layout`  
   - Verify: `layout_ready` is added to `available_outputs`.  
4. **Install preview_ready**:  
   - Action: `install_preview`  
   - Verify: `preview_ready` is added to `available_outputs`.  
5. **Install print_ready**:  
   - Action: `install_print`  
   - Verify: `print_ready` is added to `available_outputs`.  
6. **Submit Installation**:  
   - Action: `submit_installation`  
   - Confirm: Both `preview_ready` and `print_ready` are in `available_outputs` before submission.

## Cautions
- **Missing Prerequisites**: Installing `preview_ready` or `print_ready` without `layout_ready` or other dependencies will void the image.  
- **Resource Limits**: Ensure sufficient work units (11 available) for all installation steps.  
- **Redundant Installations**: Do not reinstall components already in `starting_stock` (e.g., `font_ready`, `glyph_ready`).  
- **Order Sensitivity**: Deviating from the sequence may cause prerequisite errors.  

Current observations and environment feedback always override this skill.
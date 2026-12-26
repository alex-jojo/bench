# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to achieve `preview_ready` and `print_ready` outputs, leveraging prerequisite validation and optimal installation order.

## Possible Strategies
1. Validate initial availability of `font_ready`, `glyph_ready`, and `runtime_ready` from `starting_stock`.
2. Install `layout_ready` as a prerequisite for `print_ready` (inferred from dependency failures in retrieved skills).
3. Install `preview_ready` using validated dependencies.
4. Install `print_ready` after ensuring all prerequisites (including `layout_ready`) are met.
5. Submit when both target outputs are available.

## Retrieved Lessons
- **prerequisite-validation-installation**: Validate component prerequisites before installation to avoid image voidance.
- **dependency-cu06-cu06-r11**: Sequential installation pattern for `preview_ready` using shared validation.
- **dependency-cu06-cu06-r13**: Sequential installation pattern for `print_ready` requiring `layout_ready`.
- **dependency-cu06-cu06-r14**: `print_ready` depends on `layout_ready` (confirmed via prerequisite failure analysis).

## Execution Checklist
1. **Confirm Initial State**:  
   - Use `inspect` to verify `font_ready`, `glyph_ready`, and `runtime_ready` are in `available_outputs`.  
   - Ensure `layout_ready` is not present (it must be installed for `print_ready`).  

2. **Install Layout**:  
   - Execute `install_layout` to produce `layout_ready`.  
   - (Work unit cost: 1)  

3. **Install Preview**:  
   - Execute `install_preview` to produce `preview_ready`.  
   - (Work unit cost: 1)  

4. **Install Print**:  
   - Execute `install_print` to produce `print_ready`.  
   - (Work unit cost: 1)  

5. **Submit Installation**:  
   - Execute `submit_installation` only if `preview_ready` and `print_ready` are in `available_outputs`.  

## Cautions
- Installing `print_ready` without `layout_ready` voids the image (confirmed via dependency-cu06-cu06-r14).  
- Ensure sufficient work units (minimum 3 for layout, preview, and print installations).  
- Do not reorder installations if dependencies are not explicitly validated (e.g., install `layout_ready` before `print_ready`).  
- Always inspect `available_outputs` before submission to confirm both target outputs are present.  

Current observations and environment feedback always override this skill.
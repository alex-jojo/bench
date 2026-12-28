# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to achieve the required outputs (`preview_ready` and `print_ready`) while adhering to dependency rules and resource constraints.

## Possible Strategies
1. **Inspect Current State**: Verify available outputs and prerequisites.
2. **Install Prerequisites**: Install missing components required for Preview (`screen_ready`) and Print (`layout_ready`).
3. **Install Target Components**: Install `preview_ready` and `print_ready` in sequence.
4. **Submit When Ready**: Confirm both outputs are ready and submit the work order.

## Retrieved Lessons
- **Ordered Component Installation**: Follow dependency chains to ensure prerequisites are met (e.g., `screen_ready` for `preview_ready`, `layout_ready` for `print_ready`).
- **Prerequisite Validation**: Avoid installing already-ready components to prevent voiding the image.

## Execution Checklist
1. **Inspect Current State**:  
   - Use `inspect` to confirm available outputs (`font_ready`, `glyph_ready`, `runtime_ready`) and remaining resources.
2. **Install screen_ready**:  
   - If `screen_ready` is not in `available_outputs`, install it using `install_screen`.
3. **Install preview_ready**:  
   - Use `install_preview` after confirming `screen_ready` is installed.
4. **Install layout_ready**:  
   - If `layout_ready` is not in `available_outputs`, install it using `install_layout`.
5. **Install print_ready**:  
   - Use `install_print` after confirming `layout_ready` is installed.
6. **Submit**:  
   - Use `submit_installation` only when both `preview_ready` and `print_ready` are explicitly in `available_outputs`.

## Cautions
- **Avoid Reinstalling Ready Components**: Installing already-ready components voids the image.
- **Monitor Work Units**: Ensure installations consume work units without exceeding the limit (11 units available).
- **Verify Installation Order**: Follow dependency chains to prevent missing prerequisites.
- **Submit Only When Ready**: Do not submit until both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.
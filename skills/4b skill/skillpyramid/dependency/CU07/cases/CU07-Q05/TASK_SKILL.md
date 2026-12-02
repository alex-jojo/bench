# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the required output specifications, ensuring the workstation is functional with the fewest calls.

## Possible Strategies
1. **Inspect Current State**: Check available outputs to confirm if Preview and Print are already ready.
2. **Install Missing Components**: Install Preview and Print in sequence, ensuring prerequisites are met.
3. **Submit Workstation**: Confirm both outputs are ready and submit the workstation.

## Retrieved Lessons
- **dependency-cu07-cu07-r12**: Preview requires `layout_ready` to be installed first. Install `layout_ready` before attempting to install Preview.
- **dependency-cu07-cu07-r01**: Install only necessary components. The starting stock includes `font_ready`, `glyph_ready`, and `runtime_ready`, so focus on installing `layout_ready`, `preview_ready`, and `print_ready`.
- **dependency-cu07-cu07-r15**: Install components in the correct sequence to ensure prerequisites are met.

## Execution Checklist
1. **Inspect Available Outputs**:
   - Use `inspect` to verify current outputs. Starting stock includes `font_ready`, `glyph_ready`, and `runtime_ready`. `layout_ready` is missing.
   
2. **Install Layout Component**:
   - Install `install_layout` to satisfy the prerequisite for `preview_ready`.
   - This uses one release candidate and ensures `layout_ready` is available.

3. **Install Preview Component**:
   - Install `install_preview` after `layout_ready` is installed.
   - This uses another release candidate.

4. **Install Print Component**:
   - Install `install_print` directly, as it does not require additional prerequisites.
   - This uses the final release candidate.

5. **Submit Workstation**:
   - Confirm both `preview_ready` and `print_ready` are available.
   - Use `submit_installation` to end the work order.

## Cautions
- **Release Candidates**: Only one release candidate is available. Install components in sequence to avoid exceeding the limit.
- **Prerequisites**: Ensure `layout_ready` is installed before `preview_ready` to avoid errors.
- **Work Units**: Use work units efficiently to minimize calls. Each installation consumes one work unit.
- **Single-Use Installations**: Do not install components that are already ready to prevent voiding the image.

Current observations and environment feedback always override this skill.
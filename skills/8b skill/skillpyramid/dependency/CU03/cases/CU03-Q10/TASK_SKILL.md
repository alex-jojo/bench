# Install Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to meet the target of delivering the workstation with Preview ready for use.

## Possible Strategies
1. Verify prerequisite components are available in available_outputs
2. Install the Preview component using install_preview tool
3. Submit the completed workstation when all required outputs are ready

## Retrieved Lessons
- **install-runtime-and-glyph**: Ensure foundational components are available before proceeding
- **dependency-cu03-cu03-r12**: Validate dependencies like layout_ready and text_ready before installing preview_ready

## Execution Checklist
- **State Check**: Confirm available_outputs contains layout_ready, text_ready, and other required components
- **Action**: Use `inspect` to verify available_outputs and remaining_calls
- **Decision**: If prerequisites are met, proceed with `install_preview`
- **State Check**: Confirm preview_ready is in available_outputs after installation
- **Action**: Use `submit_installation` to finalize the work order

## Cautions
- Ensure no missing prerequisites (layout_ready, text_ready) before installing preview
- Avoid installing components that are already available to prevent image voiding
- Monitor remaining_calls to ensure sufficient actions remain for submission
- Submission is only valid when all required outputs (including preview_ready) are confirmed
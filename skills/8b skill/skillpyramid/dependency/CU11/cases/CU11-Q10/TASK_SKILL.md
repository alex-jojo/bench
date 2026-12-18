# Install Preview Final

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component and submit the workstation once preview_ready is achieved, ensuring all prerequisites are met.

## Possible Strategies
1. Verify if screen_ready is already available (required prerequisite for preview)
2. Install screen_ready if missing
3. Install preview_ready
4. Submit the completed installation

## Retrieved Lessons
- **Prerequisite Awareness**: Preview requires screen_ready as a prerequisite (from dependency-cu11-cu11-r11)
- **Sequential Installation**: Follow the validated sequence of foundation → layout → pdf → screen → preview (from dependency-cu11-cu11-r11)
- **Resource Management**: Track work units (1 per installation) and remaining calls (1 per action)

## Execution Checklist
1. **Check screen_ready availability**:
   - If screen_ready is not in available_outputs, install screen
2. **Install preview_ready**:
   - Execute install_preview tool
3. **Verify completion**:
   - Confirm preview_ready is in available_outputs
4. **Submit installation**:
   - Execute submit_installation when all required outputs are ready

## Cautions
- Installing preview without screen_ready will void the image
- Ensure screen_ready is installed before preview
- Monitor remaining work units (minimum 2 required for screen + preview)
- Submit only when preview_ready is confirmed
- Do not install components out of sequence
- Each installation consumes 1 work unit and 1 call

Current observations and environment feedback always override this skill.
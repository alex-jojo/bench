# Install Preview Dependencies

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installs Preview component with necessary prerequisites and submits the work order when preview_ready is achieved.

## Possible Strategies
1. Verify available_outputs include required prerequisites
2. Install missing components in dependency order
3. Submit installation when preview_ready is confirmed

## Retrieved Lessons
- Use install-runtime-glyph for foundational prerequisites (runtime_ready, glyph_ready)
- Install screen_ready as a prerequisite for preview_ready
- Confirm all dependencies before installing preview_ready

## Execution Checklist
1. Inspect available_outputs to confirm screen_ready is missing
2. Install screen_ready using install_screen tool
3. Install preview_ready using install_preview tool
4. Submit installation with submit_installation

## Cautions
- Assumes runtime_ready and glyph_ready are already installed from starting_stock
- Requires confirmation through inspection before installation
- Submission must occur only after preview_ready is achieved
- Installing with missing prerequisites voids the image
- Work units are limited (11 available), prioritize critical installations first

Current observations and environment feedback always override this skill.
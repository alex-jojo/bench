# Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (preview_ready) when it is the only missing output required for system readiness, leveraging existing components in starting_stock.

## Possible Strategies
1. Directly install Preview since it is the only missing output required by the task
2. Verify no prerequisites are missing for Preview installation
3. Submit immediately after installation to minimize calls

## Retrieved Lessons
- dependency-cu10-cu10-r01 confirms existing components in starting_stock are already ready (export, font, glyph, pdf, raster, runtime, text)
- dependency-cu10-cu10-r06 validates no prerequisite dependencies are missing for Preview (based on available outputs)
- component-installation-dependency-management ensures proper sequencing of installation operations

## Execution Checklist
1. [Inspect] Confirm Preview is not already present in starting_stock
2. [Install Preview] Execute install_preview to generate preview_ready
3. [Verify] Confirm preview_ready is in available_outputs
4. [Submit] Execute submit_installation when all required outputs are satisfied

## Cautions
- Installing Preview when it is already present would void the image, so must confirm absence first
- Must submit immediately after installation to avoid unnecessary calls
- If Preview has unmet prerequisites (e.g., missing screen_ready), installation will void the image

Current observations and environment feedback always override this skill.
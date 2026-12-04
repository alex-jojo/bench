# Preview Installation Chain

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (preview_ready) by leveraging already-satisfied foundational dependencies and submitting the completed work order.

## Possible Strategies
Leverage the pre-existing runtime-glyph-font-text dependency chain and layout_ready from starting_stock to directly install Preview, then submit when ready.

## Retrieved Lessons
- **runtime-glyph-font-text-chain**: Confirms foundational dependencies (runtime, glyph, font, text) are already satisfied in starting_stock
- **dependency-cu05-cu05-r12**: Indicates Preview installation can build on existing base chain and requires layout_ready as immediate prerequisite

## Execution Checklist
1. Confirm starting_stock contains runtime_ready, glyph_ready, font_ready, text_ready (already verified)
2. Confirm layout_ready is present in starting_stock (already verified)
3. Execute `install_preview` to produce preview_ready
4. Verify preview_ready appears in available_outputs without voiding the image
5. Execute `submit_installation` when preview_ready is confirmed

## Cautions
- Do not reinstall components already present in starting_stock (runtime, glyph, font, text, layout)
- Ensure no hidden prerequisites exist for Preview installation beyond layout_ready
- Submit only when preview_ready is explicitly confirmed in available_outputs

Current observations and environment feedback always override this skill.
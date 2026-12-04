# Export Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (export_ready) on a workstation that already contains font_ready, glyph_ready, runtime_ready, and text_ready, while respecting dependencies and resource constraints.

## Possible Strategies
1. Use inspect to confirm current state and available resources
2. Verify dependencies (font_ready, glyph_ready, runtime_ready) using prerequisite verification
3. Install Export if not already ready
4. Submit when export_ready is achieved

## Retrieved Lessons
- **prerequisite-verification-sequence**: Always verify dependencies before installation to avoid image voiding
- **dependency-cu10-cu10-r02**: Export may depend on font_ready and glyph_ready, which are already present in starting_stock
- **dependency-cu10-cu10-r05**: Runtime is a prerequisite for Glyph, which is already satisfied in starting_stock

## Execution Checklist
1. Use inspect tool to read available_outputs and confirm:
   - font_ready, glyph_ready, runtime_ready, text_ready are present
   - export_ready is not already present
   - work_units ≥ 1 (for installation)
   - remaining_calls ≥ 2 (for installation + submission)

2. Verify dependencies through prerequisite-verification-sequence:
   - Confirm font_ready and glyph_ready are available
   - Ensure no conflicting installations exist

3. Execute install_export tool if verification succeeds

4. After installation, use submit_installation when export_ready appears in available_outputs

## Cautions
- Installing Export without verified prerequisites will void the image
- Do not install Export if font_ready or glyph_ready are missing
- Work units are limited (11 available) - avoid redundant operations
- Submit only when export_ready is confirmed in available_outputs
- If inspect shows export_ready already exists, skip installation and submit immediately

Current observations and environment feedback always override this skill.
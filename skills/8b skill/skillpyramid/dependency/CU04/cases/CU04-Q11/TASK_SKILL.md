# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation and submit the completed image, ensuring all prerequisites are met.

## Possible Strategies
Install missing components in parallel where dependencies allow, then submit. Verify prerequisites from starting_stock before installation.

## Retrieved Lessons
- **install-runtime-glyph**: Runtime and glyph are already available from starting_stock, so no need to reinstall.
- **dependency-cu04-cu04-r11**: Preview requires screen_ready (already in starting_stock).
- **dependency-cu04-cu04-r14**: Print requires raster_ready (already in starting_stock).

## Execution Checklist
1. **Check Prerequisites**: Confirm runtime_ready and glyph_ready are available from starting_stock.
2. **Install Preview**: Use install_preview tool to create preview_ready.
3. **Install Print**: Use install_print tool to create print_ready.
4. **Submit**: Use submit_installation to finalize the workstation.

## Cautions
- Ensure no missing prerequisites (e.g., screen_ready for preview, raster_ready for print).
- Work units: 2 installations (costs 2 calls) + submission (0 calls) = 2 calls total.
- Do not install redundant components (e.g., font_ready is already in starting_stock).

Current observations and environment feedback always override this skill.
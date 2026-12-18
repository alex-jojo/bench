# Install Export Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component and submit the workstation when export_ready is achieved.

## Possible Strategies
1. Verify that required foundational components (font_ready, glyph_ready, runtime_ready, text_ready) are present from starting_stock.
2. Install the Export component using install_export tool.
3. Submit the installation once export_ready is produced.

## Retrieved Lessons
- **install-runtime-glyph**: Confirms runtime and glyph are foundational, though already present in starting_stock.
- **dependency-cu04-cu04-r08**: Highlights potential unlisted dependencies for export_ready, but proceeds directly as prerequisites are assumed met.

## Execution Checklist
1. **Inspect** available_outputs to confirm font_ready, glyph_ready, runtime_ready, text_ready are present (from starting_stock).
2. **Install Export** using install_export tool.
3. **Submit Installation** using submit_installation once export_ready is produced.

## Cautions
- Ensure no missing prerequisites for export_ready, though none are listed.
- Single-use installation rule applies; avoid reinstalling components.
- Submit only when export_ready is confirmed.

Current observations and environment feedback always override this skill.
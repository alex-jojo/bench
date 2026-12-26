# Export Installation with Pre-Installed Base Dependencies

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (export_ready) when the foundational dependencies (Runtime, Glyph, Font, Text) are already present in the starting stock.

## Possible Strategies
Verify base dependencies are pre-installed, install Export component directly since no additional prerequisites are required, then submit when export_ready is achieved.

## Retrieved Lessons
- **runtime-glyph-font-text-chain**: Confirms base dependencies (Runtime, Glyph, Font, Text) are already satisfied in starting_stock
- **dependency-cu05-cu05-r01**: Suggests Export can be installed directly when base dependencies are present

## Execution Checklist
1. Use `inspect` to confirm starting_stock contains font_ready, glyph_ready, runtime_ready, text_ready (already confirmed in initial observation)
2. Check if `export_ready` is already present in available_outputs (should be absent per initial observation)
3. Execute `install_export` to produce `export_ready` (costs 1 work unit)
4. Verify `export_ready` appears in available_outputs
5. Execute `submit_installation` to complete the work order

## Cautions
- Do not install Export if `export_ready` is already present (would void the image)
- Ensure no hidden prerequisites exist for Export installation not listed in the tools
- Verify work_units are available before installation (current resources show 11 work units available)
- Installation is single-use - if Export is already installed, do not attempt reinstallation

Current observations and environment feedback always override this skill.
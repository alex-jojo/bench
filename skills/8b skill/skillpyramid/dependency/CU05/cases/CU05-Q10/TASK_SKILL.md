# Preview Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve `preview_ready` output when foundational components are already available from starting_stock.

## Possible Strategies
1. Verify prerequisite components from starting_stock
2. Install Preview component using install_preview tool
3. Submit installation when preview_ready is confirmed

## Retrieved Lessons
- Core components (runtime, glyph, font, text) are already available from starting_stock, eliminating the need for sequential installation
- Direct installation of Preview is valid since no missing prerequisites exist
- Submission should occur immediately after preview_ready is produced

## Execution Checklist
- [ ] Use `inspect` to confirm available_outputs includes: export_ready, font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready, text_ready
- [ ] Execute `install_preview` to produce `preview_ready`
- [ ] Use `submit_installation` to finalize the work order

## Cautions
- No work unit exhaustion required (11 units available)
- No missing prerequisites from starting_stock
- Single-use installation constraint is satisfied by direct installation
- Submission must occur immediately after preview_ready is confirmed

Current observations and environment feedback always override this skill.
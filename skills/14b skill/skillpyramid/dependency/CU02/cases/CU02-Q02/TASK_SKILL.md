# Export Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-component installation of Export when runtime, font, glyph, and text foundations are already satisfied.

## Possible Strategies
Direct installation of Export component leveraging existing prerequisites, followed by submission.

## Retrieved Lessons
- **dependency-cu02-cu02-r01** confirms export_ready can be installed directly when runtime, font, text, glyph, and layout foundations are satisfied.
- **dependency-cu02-cu02-r14** validates single-component installation patterns when prerequisites are already met.

## Execution Checklist
1. Use `inspect` to confirm:
   - `export_ready` is not already present
   - `runtime_ready`, `font_ready`, `glyph_ready`, and `text_ready` are present in available_outputs
   - No conflicting installations exist in episode_completed_operations

2. Execute `install_export` to produce `export_ready`

3. Execute `submit_installation` when `export_ready` is confirmed in available_outputs

## Cautions
- Do not install Export if runtime_ready or text_ready are missing (they are required foundations)
- Must submit immediately after installation to avoid resource exhaustion
- Installing Export when layout_ready is missing may cause hidden dependency failures (not explicitly documented in tool descriptions)
- Reusing this skill when other components (like PDF) are required may need additional prerequisites

Current observations and environment feedback always override this skill.
# Export Installation Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `export_ready` component on a workstation where foundational dependencies (font, glyph, runtime, text) are already available, then submit the completed workstation.

## Possible Strategies
1. Verify foundational components (font_ready, glyph_ready, runtime_ready, text_ready) are present via inspection
2. Install `export_ready` using `install_export` if not already available
3. Submit the workstation with `export_ready` as the requested output

## Retrieved Lessons
- Use the shared component installation sequence pattern from `sequential-component-installation` for dependency verification
- Follow the prerequisite validation approach from `dependency-cu08-cu08-r02` for export installation
- Apply the strict dependency enforcement from `dependency-cu08-cu08-r05` to avoid image voidance

## Execution Checklist
- [ ] Inspect available_outputs to confirm font_ready, glyph_ready, runtime_ready, text_ready are present
- [ ] Verify export_ready is not already in available_outputs (installing an existing component voids the image)
- [ ] Execute install_export to produce export_ready (costs 1 work unit)
- [ ] Submit_installation to finalize the workstation with export_ready output

## Cautions
- Installing export_ready when it's already present will permanently void the image
- Ensure all four foundational components are confirmed before proceeding
- Verify work_units (11 available) are sufficient for installation (1 unit required)
- Submission is only valid when export_ready is in available_outputs

Current observations and environment feedback always override this skill.
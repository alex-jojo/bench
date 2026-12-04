# Export and Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation when they are the only missing required outputs, using minimal calls and work units

## Possible Strategies
Verify prerequisites through inspection, install missing target components in optimal order, submit when both export_ready and preview_ready are achieved

## Retrieved Lessons
- prerequisite-verification-sequence: Verify required outputs and dependencies before installing a target component
- dependency-cu10-cu10-r02: Export Dependency Resolution with Prerequisite Verification (suggests font_ready and glyph_ready may be prerequisites for export_ready)
- dependency-cu10-cu10-r06: Glyph Installation Prerequisites and Submission Timing (confirms glyph_ready can be installed independently when runtime_ready is available)

## Execution Checklist
1. Use inspect tool to read available_outputs and remaining resources
2. Confirm export_ready is not already present in available_outputs
3. Confirm preview_ready is not already present in available_outputs
4. Verify font_ready and glyph_ready are present (potential prerequisites for export_ready)
5. If verification succeeds, install_export
6. If verification succeeds, install_preview
7. Submit when both export_ready and preview_ready are present in available_outputs

## Cautions
- Cannot install components with missing prerequisites (even if not explicitly documented)
- Installing already-ready components voids the image
- Must submit exactly when both required outputs are ready
- Work units are limited (11 available) and each installation consumes 1 unit
- Preview component may have untested dependencies not explicitly documented in tool descriptions

Current observations and environment feedback always override this skill.
# Preview Installation Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-component installation for workstation configuration requiring preview_ready output

## Possible Strategies
Verify Preview is the only missing component, install it using the dedicated tool, then submit when ready.

## Retrieved Lessons
- prerequisite-verification-sequence: Confirms dependencies before installation (used for Glyph, Layout, Print components)
- dependency-cu10-cu10-r06: Demonstrates Preview installation failure due to missing prerequisites (implies need for verification)
- dependency-cu10-cu10-r15: Shows verified dependency patterns for similar components (Raster requires Runtime, Glyph, Font, Text)

## Execution Checklist
1. Confirm preview_ready is not already in available_outputs
2. Use inspect tool to verify no unlisted prerequisites are missing for Preview
3. Execute install_preview to produce preview_ready
4. Submit installation when preview_ready is achieved

## Cautions
- Do not install Preview if any unlisted prerequisites are missing (installation is irreversible and voids the image)
- Verify dependencies using inspect before installation even if not explicitly documented
- Ensure work units are available before attempting installation
- Submit immediately after achieving preview_ready to avoid unnecessary steps

Current observations and environment feedback always override this skill.
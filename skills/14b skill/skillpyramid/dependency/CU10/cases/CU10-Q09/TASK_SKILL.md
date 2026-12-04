# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation where Export is already ready, following dependency verification and minimizing calls

## Possible Strategies
1. Confirm Export is already ready from starting_stock
2. Use prerequisite verification for Preview and Print installations
3. Install only missing components (Preview and Print)
4. Submit when all required outputs are ready

## Retrieved Lessons
- Print installation requires verification of dependencies (runtime, glyph, font, text, raster) which are already present in starting_stock
- Reuse prerequisite verification sequence to confirm installation readiness
- Avoid redundant installations that would void the image

## Execution Checklist
1. Use `inspect` to confirm export_ready is already present in available_outputs
2. Verify Preview installation prerequisites (no explicit dependencies documented, proceed if no conflicts)
3. Execute `install_preview` if not already ready
4. Verify Print installation prerequisites (runtime, glyph, font, text, raster) are all present
5. Execute `install_print` if not already ready
6. Submit using `submit_installation` when export_ready, preview_ready, and print_ready are all present

## Cautions
- Never reinstall components already present in available_outputs (e.g., Export)
- Confirm no hidden dependencies exist for Preview/Print installations
- Use minimum calls by skipping redundant installations
- Ensure work units are available before installation attempts
- Submit only when all required outputs are confirmed ready

Current observations and environment feedback always override this skill.
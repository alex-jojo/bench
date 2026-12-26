# Export Installation Sequence Planning

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (export_ready) on a workstation where it is not already present in the starting stock, following prerequisite validation and resource constraints.

## Possible Strategies
1. Use the component-installation-prerequisite-chain-pattern to validate dependencies
2. Follow the observed Export installation sequence from dependency-cu12-cu12-r01 as a reference
3. Confirm runtime dependencies through inspection before installing Export

## Retrieved Lessons
- The component-installation-prerequisite-chain-pattern establishes that sequential installation logic must validate dependencies before installation
- dependency-cu12-cu12-r01 shows that in prior cases, Export required prior installation of Runtime, Glyph, Font, and Layout
- dependency-cu12-cu12-r05 confirms Runtime is a prerequisite for Glyph in some contexts

## Execution Checklist
1. **Inspect** available_outputs to confirm export_ready status and verify remaining work_units
2. If export_ready is missing:
   a. Install Export using install_export (consumes 1 work unit)
3. After installation, **submit_installation** when export_ready is confirmed
4. Avoid installing components already present in starting_stock (font_ready, glyph_ready, runtime_ready, text_ready)
5. Ensure work_units ≥ 1 before attempting installation

## Cautions
- Do not assume Export has no prerequisites - validate through inspection if dependencies exist
- The observed sequence in dependency-cu12-cu12-r01 may not be universally required for Export
- Installing Export without verifying prerequisites could void the image if dependencies exist
- Always confirm export_ready is achieved before submission

Current observations and environment feedback always override this skill.
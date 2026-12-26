# Print Installation Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation optimization for achieving print_ready with minimal resource expenditure

## Possible Strategies
Direct installation of Print component when no prerequisites are unmet, leveraging existing runtime_ready and glyph_ready dependencies

## Retrieved Lessons
- component-installation-prerequisite-chain-pattern: Confirms no additional dependencies beyond existing runtime_ready and glyph_ready
- dependency-cu12-cu12-r05: Validates glyph_ready depends on runtime_ready (both already satisfied)
- dependency-cu12-cu12-r06: Confirms no additional prerequisites for glyph installation (already satisfied)

## Execution Checklist
1. Verify starting_stock contains required prerequisites (runtime_ready, glyph_ready)
2. Install Print component using install_print if not already present
3. Submit when print_ready is achieved using submit_installation

## Cautions
- Avoid installing redundant components already present in starting_stock
- Ensure work_units are sufficient for installation attempt (11 available)
- Do not install components with unmet prerequisites (would void image)

Current observations and environment feedback always override this skill.
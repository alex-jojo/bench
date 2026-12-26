# Preview Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation with prerequisite validation for delivering a workstation with Preview ready

## Possible Strategies
Verify current state through inspection, install Preview component if prerequisites are satisfied, then submit when all required outputs are ready

## Retrieved Lessons
- **component-installation-prerequisite-management**: Provides general framework for managing component installation dependencies by validating prerequisites before installation
- **dependency-cu09-cu09-r12**: Specifically addresses Preview installation prerequisites, noting that previous attempts failed due to missing dependencies beyond runtime, glyph, font, and text

## Execution Checklist
1. Confirm current available_outputs through inspection (already known: export_ready, font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready)
2. Verify if preview_ready is already present in available_outputs (not present in starting_stock)
3. Install Preview component using install_preview tool (no explicit prerequisites listed in tool description)
4. Submit installation when preview_ready is achieved

## Cautions
- Must ensure no installation attempts are made on already-ready components
- Although tool descriptions do not explicitly list dependencies for Preview, previous failures suggest potential hidden prerequisites (e.g., raster_ready not present in current starting_stock)
- Always inspect available_outputs before installation to confirm no missing dependencies

Current observations and environment feedback always override this skill.
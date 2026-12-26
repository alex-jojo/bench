# Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components (preview_ready AND print_ready) on a workstation where runtime_ready, font_ready, and glyph_ready are already available.

## Possible Strategies
1. Leverage existing runtime_ready from starting_stock
2. Install Preview component using install_preview
3. Install Print component using install_print
4. Submit when both required outputs are ready

## Retrieved Lessons
- runtime-installation-prerequisite confirms runtime_ready is already satisfied
- dependency-cu02-cu02-r08 demonstrates proper verification of runtime dependencies before component installation

## Execution Checklist
1. [inspect] Confirm runtime_ready is available in starting_stock (already satisfied)
2. [install_preview] Install Preview component if not already ready
3. [install_print] Install Print component if not already ready
4. [submit_installation] Submit when both preview_ready and print_ready are achieved

## Cautions
- Avoid installing components with missing prerequisites (use inspect to verify)
- Do not reinstall components that are already ready (check available_outputs first)
- Work units are limited but sufficient for this task (11 available)

Current observations and environment feedback always override this skill.
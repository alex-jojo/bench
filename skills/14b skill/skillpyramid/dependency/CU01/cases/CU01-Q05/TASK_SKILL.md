# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstation delivery with preview_ready and print_ready outputs

## Possible Strategies
Follow the dependency chain installation pattern, leveraging existing font/glyph/runtime readiness. Install Preview and Print sequentially, then submit when both are ready.

## Retrieved Lessons
- component-installation-with-dependency-chain: Ensures proper sequencing and dependency checks
- dependency-cu01-cu01-r14: Confirms Print's prerequisites are already satisfied
- dependency-cu01-cu01-r01: Validates installation order patterns for similar components

## Execution Checklist
1. Use inspect to verify current available_outputs and remaining resources
2. Install Preview component (install_preview) if not already ready
3. Install Print component (install_print) if not already ready
4. Use inspect to confirm both preview_ready and print_ready are present
5. Execute submit_installation when both required outputs are confirmed

## Cautions
- Avoid installing components that are already ready (risking image void)
- Verify no missing prerequisites for Preview/Print installation
- Monitor work_units to prevent installation failures
- Do not assume dependencies not explicitly documented in tool definitions
- Submit only when both required outputs are explicitly confirmed

Current observations and environment feedback always override this skill.
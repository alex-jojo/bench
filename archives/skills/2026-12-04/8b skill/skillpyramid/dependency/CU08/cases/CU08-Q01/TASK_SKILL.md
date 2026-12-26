# Export and Preview Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components when font, glyph, runtime, and text are already available to meet the requirement of having both export_ready and preview_ready outputs.

## Possible Strategies
1. Directly install `export_ready` and `preview_ready` since their prerequisite `text_ready` is already in starting_stock
2. Verify no missing dependencies exist before installation
3. Submit installation once both required outputs are confirmed

## Retrieved Lessons
- **dependency-cu08-cu08-r11**: Preview requires text readiness - install `install_preview` directly when `text_ready` is available
- **dependency-cu08-cu08-r01**: Export requires text readiness - install `install_export` directly when `text_ready` is available
- **runtime-glyph-font-text-installation**: Validate that text_ready is already present from starting_stock

## Execution Checklist
1. [inspect | when: verify font_ready, glyph_ready, runtime_ready, text_ready are in available_outputs]
2. [install_export | when: export_not_installed | provides: export_ready]
3. [install_preview | when: preview_not_installed | provides: preview_ready]
4. [submit_installation | when: export_ready AND preview_ready in available_outputs]

## Cautions
- Installing with missing prerequisites (e.g., text_ready) would void the image
- Work units are limited (11 available) - each installation costs 1 unit
- Submission requires all requested outputs (export_ready, preview_ready) to be ready
- Do not install unnecessary components that consume work units without purpose

Current observations and environment feedback always override this skill.
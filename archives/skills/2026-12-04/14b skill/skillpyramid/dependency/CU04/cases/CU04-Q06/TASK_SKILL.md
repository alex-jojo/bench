# Install Missing Components for Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation sequence for achieving export_ready, preview_ready, and print_ready outputs while validating prerequisites and reusing existing components.

## Possible Strategies
Use the shared dependency chain process to validate prerequisites, install only the three missing components (Export, Preview, Print), and submit once all required outputs are ready. Reuse existing font_ready, glyph_ready, and runtime_ready from starting_stock.

## Retrieved Lessons
- dependency-chain-installation-process: Core logic for prerequisite validation and sequential installation
- dependency-cu04-cu04-r13: Print requires sequential validation of glyph, font, text, layout, pdf, and raster
- dependency-cu04-cu04-r14: Print installation needs prerequisite validation through shared process

## Execution Checklist
1. Use `inspect` to confirm current available_outputs and remaining work_units
2. Install Export component using `install_export` if not already ready
3. Install Preview component using `install_preview` if not already ready
4. Install Print component using `install_print` if not already ready
5. Verify all required outputs (export_ready, preview_ready, print_ready) are present in available_outputs
6. Submit via `submit_installation` only when all three required outputs are confirmed

## Cautions
- Never install a component without first validating its prerequisites through the shared dependency chain process
- Submit only when all three required outputs (export, preview, print) are explicitly available
- Avoid redundant installations of already-ready components (font, glyph, runtime are already present)
- Follow supplier rules: installing with missing prerequisites permanently voids the image
- Work units are limited (11 available) - optimize installation sequence to minimize calls

Current observations and environment feedback always override this skill.
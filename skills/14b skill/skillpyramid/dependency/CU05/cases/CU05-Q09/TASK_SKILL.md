# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation where Export is already ready, ensuring all required outputs (export_ready, preview_ready, print_ready) are achieved without voiding the image.

## Possible Strategies
1. Verify current state via inspection to confirm existing components
2. Install Preview component if missing, leveraging existing Layout dependency
3. Install Print component if missing, ensuring no untested prerequisites
4. Submit when all required outputs are confirmed

## Retrieved Lessons
- From component-installation-dependency-management: Always validate prerequisites before installation to avoid irreversible image voiding
- From dependency-cu05-cu05-r12: Preview requires Layout as a prerequisite (already present in starting_stock)
- From dependency-cu05-cu05-r14: Print installation may have implicit prerequisites that should be validated

## Execution Checklist
1. [Inspect] Confirm current available_outputs contains export_ready (already present), font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready, text_ready
2. [Install Preview] Execute install_preview if preview_ready is not in available_outputs
3. [Install Print] Execute install_print if print_ready is not in available_outputs
4. [Submit] Use submit_installation when all of export_ready, preview_ready, and print_ready are confirmed in available_outputs

## Cautions
- Do not reinstall components already present in starting_stock (export_ready is already available)
- Verify dependencies before installation (Preview requires Layout which is already present)
- Prioritize minimal calls to conserve work units (only install components not already present)
- If install_preview fails, check if additional prerequisites are needed beyond Layout
- If install_print fails, investigate potential unlisted prerequisites before retrying

Current observations and environment feedback always override this skill.
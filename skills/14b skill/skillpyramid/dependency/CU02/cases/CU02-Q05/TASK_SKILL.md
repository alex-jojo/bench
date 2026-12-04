# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with minimal calls, leveraging existing font, glyph, and runtime prerequisites.

## Possible Strategies
1. Verify current state via inspect to confirm available outputs
2. Install missing foundational components (text, layout) required for Preview
3. Install Preview component
4. Install Raster component as prerequisite for Print
5. Install Print component
6. Submit when both preview_ready AND print_ready are explicitly ready

## Retrieved Lessons
- Print installation requires foundational components (raster) to be installed first (dependency-cu02-cu02-r13)
- Preview installation depends on existing font/glyph/runtime and requires layout_ready (dependency-cu02-cu02-r11)
- Must confirm no missing dependencies before installation (core-installation-prerequisites)

## Execution Checklist
1. [Inspect] Confirm current available_outputs contains font_ready, glyph_ready, runtime_ready (already present per starting_stock)
2. [Install Text] If text_ready is missing, execute install_text
3. [Install Layout] If layout_ready is missing, execute install_layout
4. [Install Preview] Execute install_preview (requires layout_ready)
5. [Install Raster] If raster_ready is missing, execute install_raster
6. [Install Print] Execute install_print (requires raster_ready)
7. [Submit] When both preview_ready AND print_ready are present in available_outputs, execute submit_installation

## Cautions
- Installing components with missing prerequisites voids the image
- Submit only when both required outputs are explicitly ready
- Work units are limited - prioritize essential installations
- Do not reinstall already-ready components (e.g., font_ready, glyph_ready, runtime_ready)

Current observations and environment feedback always override this skill.
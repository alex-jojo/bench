# Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components on a workstation where runtime, layout, and raster dependencies are already satisfied.

## Possible Strategies
1. Confirm existing dependencies (runtime_ready, layout_ready, raster_ready) from starting_stock
2. Install Preview component using install_preview
3. Install Print component using install_print
4. Submit when both preview_ready and print_ready are available

## Retrieved Lessons
- runtime-installation-prerequisite confirms runtime is already installed
- dependency-cu02-cu02-r08 validates layout is already present
- dependency-cu02-cu02-r16 confirms raster_ready is available for Print component

## Execution Checklist
1. [inspect] Verify starting_stock contains runtime_ready, layout_ready, and raster_ready
2. [install_preview] Install Preview component (requires layout_ready and runtime_ready)
3. [install_print] Install Print component (requires raster_ready and runtime_ready)
4. [submit_installation] Submit when both preview_ready and print_ready are available

## Cautions
- Installing components with missing prerequisites will void the image
- Verify dependencies are satisfied before installation (runtime, layout, raster)
- Do not reinstall components that are already ready
- Submit immediately when both required outputs are available

Current observations and environment feedback always override this skill.
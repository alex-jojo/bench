# Export-Preview-Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with Export already present, following dependency chains and minimizing calls.

## Possible Strategies
1. Confirm Export is already ready from starting_stock
2. Install Preview via required dependency chain (Screen → Preview)
3. Install Print via required dependency chain (Raster → Print)
4. Submit when all three required outputs are ready

## Retrieved Lessons
- **dependency-cu02-cu02-r11**: Preview requires Screen installation after core prerequisites
- **dependency-cu02-cu02-r13**: Print requires Raster installation after core prerequisites
- **dependency-cu02-cu02-r14**: Print installation requires validating prerequisite dependencies

## Execution Checklist
1. [inspect] Verify starting_stock contains export_ready (already confirmed)
2. [install_screen] Install Screen component to satisfy Preview prerequisites
3. [install_preview] Install Preview component after Screen is ready
4. [install_raster] Install Raster component to satisfy Print prerequisites
5. [install_print] Install Print component after Raster is ready
6. [submit_installation] Submit when all required outputs (export_ready, preview_ready, print_ready) are confirmed

## Cautions
- Do not reinstall Export as it's already present in starting_stock
- Verify Screen and Raster installations are required even with core prerequisites met
- Submit only when all three required outputs are confirmed ready
- Installing components out of sequence may void the image

Current observations and environment feedback always override this skill.
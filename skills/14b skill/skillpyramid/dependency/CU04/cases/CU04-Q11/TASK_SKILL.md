# Preview and Print Installation Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install missing Preview and Print components on a workstation where font, glyph, layout, pdf, raster, runtime, screen, and text components are already present in starting_stock.

## Possible Strategies
1. Direct installation of Preview and Print components using available work units
2. Verify component readiness through inspection before installation
3. Submit only when both required outputs are explicitly ready

## Retrieved Lessons
- From component-installation-dependency-management: 
  - Always validate prerequisites using inspect before installing components
  - Reuse existing outputs from starting_stock to avoid redundant installations
  - Submit only when all required outputs are explicitly ready

- From dependency-cu04-cu04-r13:
  - Print installation may require prior components (glyph, font, text, layout, pdf, raster)
  - These components are already present in starting_stock
  - Install Print after confirming all dependencies are satisfied

- From dependency-cu04-cu04-r15:
  - Raster installation required sequential dependencies, but these are already satisfied in starting_stock
  - Independent components can be installed in any order when dependencies are met

## Execution Checklist
1. [Inspect] Verify current available_outputs to confirm Preview and Print are not already ready
2. [Install Preview] Use install_preview tool if Preview is not already ready
3. [Install Print] Use install_print tool if Print is not already ready
4. [Submit] Use submit_installation when both preview_ready and print_ready are confirmed in available_outputs

## Cautions
- Do not install components already present in starting_stock
- Single-use installation attempts may void the image if prerequisites are missing
- Work units are limited (11 available) - avoid unnecessary installations
- Always confirm component readiness through inspection before installation
- Submit only when both required outputs are explicitly ready in available_outputs

Current observations and environment feedback always override this skill.
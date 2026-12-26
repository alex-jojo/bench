# Print Installation Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation when target output (print_ready) is the only required component and prerequisites are already satisfied

## Possible Strategies
Directly install Print component since all required prerequisites are already present in starting_stock, then submit the completed image

## Retrieved Lessons
- component-installation-prerequisite-management: Ensures proper dependency handling by verifying available_outputs before installation
- dependency-cu09-cu09-r06: Validates prerequisites are met before installation, confirming that print_ready requires untested dependencies that may already be satisfied
- dependency-cu09-cu09-r16: Confirms raster and runtime dependencies are already satisfied through starting_stock

## Execution Checklist
1. Use inspect to verify available_outputs contains font_ready, glyph_ready, layout_ready, pdf_ready, raster_ready, runtime_ready from starting_stock
2. Check if print_ready is already present in available_outputs
3. If print_ready is missing, execute install_print (costs 1 work unit and 1 call)
4. After installation, use inspect to confirm print_ready is available
5. When print_ready is confirmed, execute submit_installation (costs 0 work units and 1 call)

## Cautions
- Installing Print when prerequisites are missing will void the image (per dependency-cu09-cu09-r06)
- Must avoid redundant installations of already-present components (starting_stock already contains 6 components)
- Submit only when print_ready is explicitly achieved (not just installed)
- Work units are limited (11 available) but installation only requires 1 unit for Print

Current observations and environment feedback always override this skill.
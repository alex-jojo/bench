# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstations requiring preview_ready and print_ready outputs when starting_stock already contains font, glyph, layout, pdf, raster, runtime, screen, and text components.

## Possible Strategies
Install Preview and Print components directly using their respective installation tools, leveraging existing starting_stock components as prerequisites. Submit once both required outputs are achieved.

## Retrieved Lessons
- From dependency-cu11-cu11-r14: Print Component Dependency Analysis confirms no additional dependencies beyond what's already in starting_stock (runtime_ready, font_ready, glyph_ready, layout_ready, text_ready).
- From dependency-cu11-cu11-r12: Preview Dependency on Layout confirms layout_ready is already satisfied in starting_stock.
- From dependency-cu11-cu11-r08: Dependency-Aware Installation for Target Output validates direct installation approach for required outputs.

## Execution Checklist
1. Use `inspect` to verify current available_outputs and confirm absence of preview_ready and print_ready
2. Execute `install_preview` to produce preview_ready (requires no additional prerequisites beyond starting_stock)
3. Execute `install_print` to produce print_ready (requires no additional prerequisites beyond starting_stock)
4. Use `submit_installation` when both preview_ready and print_ready are present in available_outputs

## Cautions
- Ensure work_units are sufficient (current resources show 11 available)
- Avoid installing components already marked as ready in starting_stock
- Do not install components not explicitly required for the target output (preview_ready and print_ready)
- If installation fails with "missing_processing_prerequisite", inspect available_outputs to identify unmet dependencies

Current observations and environment feedback always override this skill.
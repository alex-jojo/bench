# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation with minimal calls while respecting component dependencies and avoiding irreversible failures.

## Possible Strategies
1. Validate dependencies for Export, Preview, and Print using component installation rules.
2. Install missing prerequisites (e.g., Layout for Preview, Raster for Print) before target components.
3. Install components in the correct order to avoid voiding the work image.
4. Submit only when all required outputs are ready.

## Retrieved Lessons
- **Component Installation Dependency Validation and Ordering**: Validate dependencies and determine correct installation order to avoid irreversible failures.
- **Preview Dependency on Layout**: Preview requires Layout to be installed first.
- **Print Installation Workflow**: Print may require Raster to be installed before it can succeed.

## Execution Checklist
1. **Inspect** the current `available_outputs` to confirm starting_stock (font_ready, glyph_ready, runtime_ready) and identify missing components (export_ready, preview_ready, print_ready).
2. **Install Layout** (`install_layout`) if not already present, as it is a prerequisite for both Export and Preview.
3. **Install Export** (`install_export`) after Layout is ready.
4. **Install Preview** (`install_preview`) after Layout is ready.
5. **Install Raster** (`install_raster`) if not already present, as it is likely a prerequisite for Print.
6. **Install Print** (`install_print`) after Raster is ready.
7. **Submit Installation** (`submit_installation`) only when all required outputs (export_ready, preview_ready, print_ready) are confirmed ready.

## Cautions
- Installing components with unmet prerequisites (e.g., Preview without Layout) will void the work image.
- Always verify dependencies before installation to avoid irreversible failures.
- Work units and calls are limited resources; optimize the sequence to minimize calls.
- Reuse existing outputs from `starting_stock` (font_ready, glyph_ready, runtime_ready) to avoid redundant installations.

Current observations and environment feedback always override this skill.
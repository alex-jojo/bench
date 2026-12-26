# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation with dependencies satisfied, using minimal work units and calls.

## Possible Strategies
1. **Dependency Chain Execution**: Follow known prerequisite sequences for each target component.
2. **Resource Optimization**: Install only required components, avoiding redundant steps.
3. **Immediate Submission**: Submit once all required outputs are confirmed ready.

## Retrieved Lessons
- **Component Installation Dependency Management**: Requires verifying prerequisites before installing components to avoid voiding the image.
- **Submit Immediately Upon Required Output Completion**: Submit as soon as all required outputs are ready to minimize resource use.

## Execution Checklist
1. **Inspect** the current state to confirm available outputs (`font_ready`, `glyph_ready`, `runtime_ready` are present).
2. **Install Layout** (`layout_ready`) to satisfy Preview's dependency chain.
3. **Install Screen** (`screen_ready`) to complete Preview's prerequisites.
4. **Install Preview** (`preview_ready`) after Layout and Screen are ready.
5. **Install Text** (`text_ready`) to satisfy Export's dependency chain.
6. **Install Raster** (`raster_ready`) to proceed with Export.
7. **Install PDF** (`pdf_ready`) to finalize Export's prerequisites.
8. **Install Export** (`export_ready`) after Text, Raster, and PDF are ready.
9. **Install Print** (`print_ready`) (no known dependencies, install directly).
10. **Submit Installation** once `export_ready`, `preview_ready`, and `print_ready` are all confirmed in `available_outputs`.

## Cautions
- **Dependency Violations**: Never install a component without verifying its prerequisites (e.g., `preview_ready` requires `layout_ready` and `screen_ready`).
- **Resource Constraints**: Each installation consumes one work unit. Avoid unnecessary steps to preserve remaining units.
- **Redundant Installs**: Do not reinstall components already present in `starting_stock` (e.g., `font_ready`, `glyph_ready`, `runtime_ready`).
- **Submission Timing**: Submit only after all required outputs are explicitly ready to avoid incomplete work orders.

Current observations and environment feedback always override this skill.
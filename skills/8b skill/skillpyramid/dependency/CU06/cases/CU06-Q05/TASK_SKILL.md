# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target output requirements, leveraging sequential dependencies and available resources.

## Possible Strategies
1. Verify starting_stock contains required prerequisites (font_ready, glyph_ready, runtime_ready)
2. Install sequential dependencies up to Print requirements (layout_ready, raster_ready)
3. Install target components (preview_ready, print_ready)
4. Submit installation when both outputs are ready

## Retrieved Lessons
- **dependency-cu06-cu06-r16**: Raster_ready is a prerequisite for Print installation
- **dependency-cu06-cu06-r14**: Print requires layout_ready as a prerequisite
- **sequential-component-installation**: Components must be installed in sequence to satisfy dependencies

## Execution Checklist
1. **Inspect** available_outputs to confirm starting_stock contains font_ready, glyph_ready, runtime_ready
2. **Install text_ready** (required prerequisite for layout installation)
3. **Install layout_ready** (required prerequisite for raster and print)
4. **Install raster_ready** (required prerequisite for print)
5. **Install preview_ready** (target component)
6. **Install print_ready** (target component)
7. **Submit_installation** when both preview_ready and print_ready are in available_outputs

## Cautions
- Installing components with missing prerequisites will void the image
- Work units are limited (11 available) - each installation attempt consumes 1 work unit
- Verify available_outputs before each installation to avoid redundant steps
- Do not install unnecessary components (e.g., export, screen) beyond required outputs
- Submission requires both preview_ready AND print_ready to be available
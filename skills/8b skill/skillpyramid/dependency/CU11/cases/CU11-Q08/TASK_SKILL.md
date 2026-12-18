# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with pre-existing foundational components (font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready) to meet the target output requirements.

## Possible Strategies
1. Verify missing components (export_ready and print_ready)
2. Install required components in optimal order
3. Confirm all required outputs are ready
4. Submit completed installation

## Retrieved Lessons
- **install-runtime-glyph-font-sequence**: Foundation components are already present in starting_stock, so no need to reinstall
- **dependency-cu11-cu11-r14**: Print installation requires layout_ready and text_ready (already present), so no additional prerequisites needed

## Execution Checklist
1. **Inspect available_outputs** to confirm export_ready and print_ready are missing
2. **Install export** using `install_export` (consumes 1 work unit, 1 call)
3. **Install print** using `install_print` (consumes 1 work unit, 1 call)
4. **Submit installation** using `submit_installation` (0 work units, 1 call)

## Cautions
- Ensure no missing prerequisites for Export/Print (already satisfied by starting_stock)
- Verify work units (11 available, 2 required for installation)
- Avoid installing already-ready components
- Submit only when both export_ready and print_ready are confirmed
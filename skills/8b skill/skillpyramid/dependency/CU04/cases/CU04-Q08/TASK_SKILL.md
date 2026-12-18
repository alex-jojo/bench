# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with existing foundational components (font_ready, glyph_ready, layout_ready, pdf_ready, raster_ready, runtime_ready, text_ready) to meet the target output of export_ready AND print_ready.

## Possible Strategies
1. Verify starting_stock components are available
2. Install missing Export component (install_export)
3. Install missing Print component (install_print)
4. Submit completed workstation

## Retrieved Lessons
- **install-runtime-glyph**: Foundation for component workflows, but runtime_ready and glyph_ready are already in starting_stock.
- **dependency-cu04-cu04-r14**: Print installation requires raster_ready (already present in starting_stock).

## Execution Checklist
1. **Inspect available_outputs** to confirm export_ready and print_ready are not present
2. **Install export_ready** using install_export tool (costs 1 work unit)
3. **Install print_ready** using install_print tool (costs 1 work unit)
4. **Submit installation** using submit_installation tool when both outputs are ready

## Cautions
- Ensure no missing prerequisites for Export/Print (none required beyond starting_stock)
- Verify work_units (11 available) and remaining_calls (13) before installation
- Do not install Export/Print if any prerequisite is missing (e.g., raster_ready for Print)
- Submit only when both export_ready and print_ready are confirmed in available_outputs

Current observations and environment feedback always override this skill.
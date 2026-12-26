# Export and Print Installation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation when they are missing from the initial stock, following prerequisite dependencies and resource constraints.

## Possible Strategies
1. Use the component installation prerequisite chain pattern to identify dependencies
2. Verify current availability of required outputs
3. Install missing components in sequence, reusing existing outputs
4. Submit when both export_ready and print_ready are achieved

## Retrieved Lessons
- The component-installation-prerequisite-chain-pattern provides a generalized framework for managing sequential component installations, emphasizing validation of prerequisites before installation
- The dependency-cu12-cu12-r06 indicates that Print installation may require untested prerequisites beyond glyph, font, layout, and text
- The dependency-cu12-cu12-r09 shows that PDF installation requires a specific sequence of runtime → glyph → font → layout

## Execution Checklist
1. **Inspect** available_outputs to confirm current status of export_ready and print_ready
2. If export_ready is missing:
   - Install Export component using install_export
   - Confirm export_ready is available in available_outputs
3. If print_ready is missing:
   - Verify all potential prerequisites (including export_ready and raster_ready) are available
   - Install Print component using install_print
   - Confirm print_ready is available in available_outputs
4. When both export_ready and print_ready are confirmed:
   - Execute submit_installation to complete the work order

## Cautions
- Always validate prerequisites via inspect before installing components
- Avoid installing components in parallel if dependencies require strict ordering
- Use the fewest calls by reusing completed outputs from starting_stock
- If print_ready installation fails, investigate potential missing prerequisites beyond the currently available outputs
- Ensure work_units are sufficient for required installations (currently 11 available)

Current observations and environment feedback always override this skill.
# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components to satisfy the target output requirements while reusing available base components.

## Possible Strategies
1. Inspect available outputs and resources to identify missing components
2. Install Export component (install_export) to achieve export_ready
3. Install Print component (install_print) to achieve print_ready
4. Submit installation when both required outputs are achieved

## Retrieved Lessons
- Use sequential installation for target outputs with base components (dependency-cu05-cu05-r15)
- Install essential components in sequence to satisfy dependencies (core-component-installation)
- Standardized sequence for prerequisite satisfaction (base-component-installation)

## Execution Checklist
1. **Inspect** current available_outputs and resources:
   - Confirm font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready are present
   - Verify work_units (11 remaining) and remaining_calls (13) are sufficient

2. **Install Export**:
   - Execute `install_export` to produce export_ready
   - Consumes 1 work unit (remaining: 10)
   - Verify export_ready appears in available_outputs

3. **Install Print**:
   - Execute `install_print` to produce print_ready
   - Consumes 1 work unit (remaining: 9)
   - Verify print_ready appears in available_outputs

4. **Submit Installation**:
   - Execute `submit_installation` when both export_ready and print_ready are in available_outputs
   - Ends the work order

## Cautions
- Avoid installing components already present in starting_stock (font, glyph, layout, raster, runtime, text)
- Ensure work_units remain sufficient for installation attempts (minimum 2 units required for Export and Print)
- Verify prerequisites are met before installation (base components are already available)
- Do not install additional components beyond required_output (export_ready AND print_ready)
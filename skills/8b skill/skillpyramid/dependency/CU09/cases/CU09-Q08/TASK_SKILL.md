# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the target of having both `export_ready` and `print_ready` outputs, leveraging existing starting stock components.

## Possible Strategies
1. Validate prerequisites for `export_ready` and `print_ready` using prerequisite checks
2. Install missing components in dependency order
3. Confirm both outputs are ready before submission

## Retrieved Lessons
- Use prerequisite validation before installing critical components (from dependency-cu09-cu09-r06)
- Follow sequential installation patterns for export readiness (from dependency-cu09-cu09-r01)
- Validate font installation as reference for dependency checks (from dependency-cu09-cu09-r03)

## Execution Checklist
1. **Inspect Initial State**: 
   - Use `inspect` to confirm available_outputs includes: font_ready, glyph_ready, layout_ready, pdf_ready, raster_ready, runtime_ready
   - Verify work_units: 11 remaining

2. **Validate Export Prerequisites**: 
   - Confirm `font_ready`, `glyph_ready`, `layout_ready`, `pdf_ready`, `runtime_ready` are present (already in starting stock)
   - Use `validate-component-prerequisites` to ensure no missing dependencies

3. **Install Export Component**: 
   - Execute `install_export` to produce `export_ready`
   - Consume 1 work unit (remaining: 10)

4. **Validate Print Prerequisites**: 
   - Confirm `raster_ready` is present (from starting stock)
   - Use `validate-component-prerequisites` to ensure no missing dependencies

5. **Install Print Component**: 
   - Execute `install_print` to produce `print_ready`
   - Consume 1 work unit (remaining: 9)

6. **Submit Installation**: 
   - Verify `export_ready` and `print_ready` are in available_outputs
   - Execute `submit_installation` to complete the work order

## Cautions
- Installing without prerequisite validation causes irreversible failure
- Limited work_units (11 available) require efficient installation order
- Starting stock already includes font_ready, glyph_ready, layout_ready, pdf_ready, raster_ready, runtime_ready
- Ensure no missing dependencies for print_ready (assumed to require raster_ready from starting stock)
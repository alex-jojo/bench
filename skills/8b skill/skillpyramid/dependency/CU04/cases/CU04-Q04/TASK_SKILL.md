# Install Print Component

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installs the Print component (`print_ready`) when prerequisites are confirmed and required outputs are met, ensuring the workstation is ready for use.

## Possible Strategies
1. Verify runtime and glyph dependencies are available via inspection
2. Install Print component using install_print tool
3. Submit installation when print_ready is produced

## Retrieved Lessons
- **dependency-cu04-cu04-r14**: Print Installation Prerequisites with Shared Runtime/Glyph Setup confirms runtime/glyph dependencies are required for print_ready
- **install-runtime-glyph**: Foundational prerequisites for component workflows validate dependency approach
- **dependency-cu04-cu04-r10**: PDF installation prerequisites with shared runtime/glyph setup demonstrates dependency validation methodology

## Execution Checklist
1. **Inspect available_outputs** to confirm runtime_ready and glyph_ready are present (already in starting_stock)
2. **Install print_ready** using install_print tool
3. **Submit installation** with submit_installation tool when print_ready is produced

## Cautions
- Ensure no missing prerequisites (runtime_ready and glyph_ready are already in starting_stock)
- Verify work_units availability (11 units remain)
- Maintain installation order to avoid voiding the image
- Do not install print_ready if raster_ready is required (unconfirmed dependency from previous failures)

Current observations and environment feedback always override this skill.
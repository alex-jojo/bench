# Install Print Ready Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) on the workstation by directly installing the required component, leveraging existing foundational components from starting_stock.

## Possible Strategies
1. Confirm foundational components (glyph_ready, runtime_ready) are available from starting_stock
2. Install Print component using install_print tool
3. Submit installation when print_ready is confirmed

## Retrieved Lessons
- install-runtime-glyph: Foundation for component workflows requires runtime_ready and glyph_ready
- dependency-cu04-cu04-r14: Print installation may require additional components like raster_ready, but this task assumes direct installation is possible

## Execution Checklist
- [ ] Inspect available_outputs to confirm glyph_ready and runtime_ready are present
- [ ] Install print_ready using install_print tool
- [ ] Submit installation with submit_installation when print_ready is confirmed

## Cautions
- Ensure no missing prerequisites (like raster_ready if required)
- Validate available_outputs before installation
- Confirm work_units sufficiency (11 available)
- Avoid installing print_ready without confirming all dependencies

Current observations and environment feedback always override this skill.
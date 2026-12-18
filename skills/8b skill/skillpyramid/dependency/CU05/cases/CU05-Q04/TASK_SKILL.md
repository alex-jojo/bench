# Install Print Ready with Base Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component directly when base components (font, glyph, raster, runtime, text) are pre-supplied in starting_stock, then submit the completed workstation.

## Possible Strategies
1. Inspect available_outputs to confirm base components are present
2. Install print_ready component using install_print tool
3. Submit installation when print_ready is confirmed

## Retrieved Lessons
- **dependency-cu05-cu05-r13**: Requires sequential installation of base components (runtime → glyph → font → text → raster → print), but starting_stock already includes these
- **core-component-installation**: Standardized sequence for prerequisite satisfaction, but not needed here due to pre-supplied components
- **base-component-installation**: Confirms runtime_ready is available from starting_stock, which is already satisfied

## Execution Checklist
1. **Inspect** available_outputs to verify font_ready, glyph_ready, raster_ready, runtime_ready, text_ready are present
2. **Install print** using `install_print` tool (produces print_ready)
3. **Submit installation** using `submit_installation` tool when print_ready is confirmed in available_outputs

## Cautions
- Assumes all dependencies are met in starting_stock; requires verification through inspect before installation
- Work units must be available for installation (1 work unit consumed by install_print)
- Installing print_ready without verifying base components would void the image
- Submission occurs only after print_ready is confirmed in available_outputs

Current observations and environment feedback always override this skill.
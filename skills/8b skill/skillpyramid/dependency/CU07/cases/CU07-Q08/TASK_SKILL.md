# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components to meet the workstation's target requirements and submit when both are ready.

## Possible Strategies
1. Verify Export and Print are not already installed
2. Install Export component using install_export tool
3. Install Print component using install_print tool
4. Submit the completed workstation

## Retrieved Lessons
- Use the runtime-glyph-installation sequence for shared prerequisites (already satisfied in starting_stock)
- Install components only when missing to avoid voiding the image
- Monitor work units for installation costs

## Execution Checklist
1. **Check Availability**: Confirm export_ready and print_ready are not in available_outputs
2. **Install Export**: Execute `install_export` to produce export_ready (consumes 1 work unit)
3. **Install Print**: Execute `install_print` to produce print_ready (consumes 1 work unit)
4. **Submit Workstation**: Execute `submit_installation` when both required outputs are available

## Cautions
- Installing already-ready components will void the image
- Ensure all prerequisites for Export/Print are met (raster_ready is already available)
- Monitor remaining work units (11 available, 2 used for installations)
- Submission succeeds only when both export_ready and print_ready are present
Current observations and environment feedback always override this skill.
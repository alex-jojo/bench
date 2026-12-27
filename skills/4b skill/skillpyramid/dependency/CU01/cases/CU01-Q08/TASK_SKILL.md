# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation to meet the required outputs, ensuring compliance with installation rules and resource management.

## Possible Strategies
Install the Export and Print components directly since they are not in the starting_stock. Use the install_export and install_print tools to achieve the required outputs.

## Retrieved Lessons
- Use the install_export tool to achieve export_ready.
- Use the install_print tool to achieve print_ready.
- Ensure that no already-ready components are installed to avoid voiding the image.

## Execution Checklist
1. **Inspect** available_outputs to confirm that export_ready and print_ready are not already present.
2. **Install Export** using the install_export tool to produce export_ready.
3. **Install Print** using the install_print tool to produce print_ready.
4. **Submit** the workstation using submit_installation once both components are ready.

## Cautions
- Do not install components that are already ready (e.g., font_ready, glyph_ready) as it voids the image.
- Monitor work_units to ensure sufficient resources for installation.
- Submit only when both export_ready and print_ready are confirmed in available_outputs.

Current observations and environment feedback always override this skill.
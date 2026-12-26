# Export and Preview Installation Utility

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation when they are missing from the initial stock, following prerequisite dependencies to avoid image voiding.

## Possible Strategies
1. Use the inspect tool to identify missing components and available resources
2. Follow prerequisite chains for Export and Preview components based on observed patterns
3. Install missing components in dependency-compliant order
4. Submit when both required outputs are ready

## Retrieved Lessons
- **component-installation-prerequisite-chain-pattern**: Manages sequential installation dependencies by validating prerequisites before installation
- **component-installation-prerequisite-chain-validation**: Validates installation prerequisites through inspection and ordered execution
- **dependency-cu12-cu12-r12**: Preview installation may require additional components beyond font, glyph, and text (e.g., layout or raster)

## Execution Checklist
1. **Inspect** available_outputs to confirm current state of export_ready and preview_ready
2. If export_ready is missing:
   - Install_export (requires runtime_ready, which is already in starting_stock)
3. If preview_ready is missing:
   - Check if layout_ready or raster_ready are present in available_outputs
   - If not, install_layout or install_raster (whichever is required based on observed patterns)
   - Install_preview after prerequisites are met
4. **Submit_installation** when both export_ready AND preview_ready are confirmed in available_outputs

## Cautions
- Do not install components that are already present in available_outputs
- Ensure all prerequisites are met before installing Export or Preview
- Monitor work_units to avoid exhausting resources (11 available)
- If preview installation fails, consider additional prerequisites like layout or raster
- Use the fewest calls by reusing completed outputs and avoiding redundant installations

Current observations and environment feedback always override this skill.
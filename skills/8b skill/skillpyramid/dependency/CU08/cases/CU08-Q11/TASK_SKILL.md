# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with existing foundational elements to meet the required outputs.

## Possible Strategies
1. Verify available outputs and resources
2. Install missing dependencies in sequence
3. Install Preview and Print components
4. Submit completed workstation

## Retrieved Lessons
- Use sequential-component-installation to ensure all dependencies are met
- Install PDF component if missing as it's a prerequisite for Print
- Verify all required outputs are available before submission

## Execution Checklist
1. **Inspect** available_outputs and remaining resources to confirm foundational components (font, glyph, layout, raster, runtime, screen, text) are present
2. **Install PDF** component using `install_pdf` if not already available
3. **Install Preview** component using `install_preview` to achieve `preview_ready`
4. **Install Print** component using `install_print` to achieve `print_ready`
5. **Submit installation** when both target outputs are confirmed in `available_outputs`

## Cautions
- Installing missing prerequisites at any step voids the image
- Ensure all required components are installed before submission
- Work units are limited (11 available), use them judiciously
- Do not install components that are already ready in the starting stock

Current observations and environment feedback always override this skill.
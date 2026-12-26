# Export Component Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (export_ready) on a workstation with minimal resource expenditure, ensuring all prerequisites are met and avoiding image voiding.

## Possible Strategies
1. Use prerequisite validation from component-installation-sequencing-with-prerequisite-validation to identify dependencies
2. Follow dependency-cu07-cu07-r01's observed sequence but validate layout_ready as a confirmed prerequisite per dependency-cu07-cu07-r02

## Retrieved Lessons
- **component-installation-sequencing-with-prerequisite-validation**: Provides pattern for validating installation sequences through inspection and prerequisite checks
- **dependency-cu07-cu07-r02**: Confirms layout_ready is a mandatory prerequisite for install_export despite tool descriptions not explicitly listing dependencies

## Execution Checklist
1. **Inspect** the current image to verify available outputs and remaining resources
2. **Check for layout_ready** in available_outputs:
   - If missing, install_layout (costs 1 work unit and 1 call)
3. **Install_export** (costs 1 work unit and 1 call)
4. **Submit_installation** when export_ready is confirmed in available_outputs

## Cautions
- Always validate layout_ready before install_export despite tool descriptions not explicitly listing it as a prerequisite
- Avoid installing components already present in starting_stock (font_ready, glyph_ready, runtime_ready, text_ready)
- Submit only when export_ready is explicitly present in available_outputs to prevent voiding the image
- If work_units drop below 1, installation attempts will fail silently

Current observations and environment feedback always override this skill.
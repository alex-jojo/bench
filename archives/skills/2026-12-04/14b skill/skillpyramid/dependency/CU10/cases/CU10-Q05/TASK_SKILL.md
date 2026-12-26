# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with minimal calls, ensuring all required outputs (preview_ready AND print_ready) are achieved without voiding the image

## Possible Strategies
1. Verify current state with inspect
2. Install Preview first if dependencies are met
3. Install required Print dependencies (text, raster) before installing Print
4. Submit when both required outputs are ready

## Retrieved Lessons
- Use prerequisite-verification-sequence before installing any component to avoid voiding the image
- Print installation may require text_ready and raster_ready as dependencies (based on dependency-cu10-cu10-r13)
- Preview installation may succeed with existing font_ready, glyph_ready, and runtime_ready (based on dependency-cu10-cu10-r06)

## Execution Checklist
1. Use inspect tool to confirm current available_outputs and remaining work units
2. If preview_ready is not present, execute install_preview
3. If text_ready is not present, execute install_text
4. If raster_ready is not present, execute install_raster
5. If print_ready is not present, execute install_print
6. Use submit_installation when both preview_ready and print_ready are present in available_outputs

## Cautions
- Never install a component without first verifying prerequisites using prerequisite-verification-sequence
- Monitor work_units consumption to avoid exhausting resources
- Do not exceed remaining_calls limit (currently 13)
- Avoid installing components with unmet prerequisites that could void the image
- Always submit when both required outputs are confirmed ready

Current observations and environment feedback always override this skill.
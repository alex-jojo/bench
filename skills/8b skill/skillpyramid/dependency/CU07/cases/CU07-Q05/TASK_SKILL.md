# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to satisfy the workstation's target output of `preview_ready` and `print_ready`, leveraging sequential prerequisite validation and shared installation workflows.

## Possible Strategies
1. Validate sequential prerequisites using existing stock components
2. Install required components in prerequisite order
3. Submit installation when both target outputs are achieved

## Retrieved Lessons
- Use sequential-prerequisite-installation for prerequisite validation (dependency-cu07-cu07-r11, dependency-cu07-cu07-r14)
- Ensure runtime_ready is confirmed before proceeding (dependency-cu07-cu07-r19)
- Verify all prerequisites are met before installing final components (dependency-cu07-cu07-r12)

## Execution Checklist
1. **Inspect** available_outputs to confirm font_ready, glyph_ready, runtime_ready are present
2. **Install text_ready** (required prerequisite for Print and potential Preview dependencies)
3. **Install layout_ready** (required for Print and potential Preview dependencies)
4. **Install export_ready** (direct prerequisite for Print)
5. **Install preview_ready** after confirming all prerequisites
6. **Install print_ready** after confirming export_ready
7. **Submit_installation** when both preview_ready and print_ready are available

## Cautions
- Missing prerequisites will void the image (dependency-cu007-cu07-r12)
- Work units are limited (11 available) - optimize installation order
- Installation order may affect success - follow sequential dependencies
- Do not install components without confirming prerequisites
- Submit only when both required outputs are confirmed in available_outputs
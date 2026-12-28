# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the required outputs of preview_ready and print_ready, leveraging existing pre-supplied components and minimal resource usage.

## Possible Strategies
1. Inspect the current state to verify if Preview and Print are already ready.
2. Install missing components in the correct sequence, ensuring prerequisites are met.
3. Submit the workstation once both Preview and Print are ready.

## Retrieved Lessons
- **Preview Installation (dependency-cu07-cu07-r11):** Install components in sequence: runtime → glyph → font → text → layout → screen → preview.
- **Print Installation (dependency-cu07-cu07-r13):** Install components in sequence: runtime → glyph → font → text → layout → raster → pdf → print.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm Preview and Print are not already ready.
2. **Install PDF** if not already ready (required for Print installation).
3. **Install Preview** (prerequisites: runtime, glyph, font, text, layout, screen).
4. **Install Print** (prerequisites: runtime, glyph, font, text, layout, raster, pdf).
5. **Submit** the workstation once both preview_ready and print_ready are confirmed.

## Cautions
- Avoid installing components that are already ready to prevent voiding the image.
- Ensure components are installed in the correct sequence to meet prerequisites.
- Use work units efficiently to minimize calls and resource consumption.
- If a component is missing, install it before proceeding to the next step.
- Submit only when both required outputs (preview_ready and print_ready) are confirmed.

Current observations and environment feedback always override this skill.
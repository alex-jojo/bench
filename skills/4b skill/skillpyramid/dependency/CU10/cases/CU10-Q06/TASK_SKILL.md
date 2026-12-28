# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components in the correct sequence, ensuring all dependencies are met and no redundant installations occur.

## Possible Strategies
1. **Check Dependencies**: Verify that all prerequisites for each component are installed.
2. **Install in Sequence**: Follow a sequential installation pattern to avoid invalid installations.
3. **Submit When Ready**: Submit the work image once all required outputs are confirmed as ready.

## Retrieved Lessons
- **dependency-cu10-cu10-r12**: Preview requires Runtime, Font, Glyph, Layout, and Screen. Install these first.
- **dependency-cu10-cu10-r13**: Use a sequential installation pattern to ensure components are installed in the correct order.
- **dependency-cu10-cu10-r08**: Follow a standardized installation sequence to meet dependencies and avoid voiding the image.

## Execution Checklist
1. **[inspect]** Check available_outputs to confirm current state.
2. **[install_layout]** Install Layout if not already ready (required for Preview).
3. **[install_screen]** Install Screen if not already ready (required for Preview).
4. **[install_preview]** Install Preview after Layout and Screen are ready.
5. **[install_export]** Install Export if not already ready.
6. **[install_print]** Install Print if not already ready.
7. **[submit_installation]** Submit when all requested outputs (export_ready, preview_ready, print_ready) are confirmed.

## Cautions
- Avoid installing components already present in starting_stock (font_ready, glyph_ready, runtime_ready).
- Ensure work_units are available for each installation step.
- Check for missing prerequisites before installing each component to prevent voiding the image.
- Submit only when all required outputs are explicitly present in available_outputs.
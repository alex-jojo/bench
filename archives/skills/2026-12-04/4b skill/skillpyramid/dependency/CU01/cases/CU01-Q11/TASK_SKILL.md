# Install Preview and Print for Workstation Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components in the correct sequence to achieve the required outputs, ensuring no voiding of the image due to missing prerequisites.

## Possible Strategies
1. Inspect the current state of available outputs to identify missing components.
2. Install prerequisite components (layout_ready, pdf_ready) if not already present.
3. Install Preview and Print components in sequence.
4. Submit the work order when both outputs are confirmed as ready.

## Retrieved Lessons
- **dependency-cu01-cu01-r11**: Use a shared installation sequence for prerequisite components (runtime, glyph, font, text, layout, pdf) before installing Preview.
- **dependency-cu01-cu01-r20**: Install components in the specified sequence to avoid voiding the image.
- **dependency-cu01-cu01-r15**: Delegate prerequisite installations to a shared sequence for standardized workflows.

## Execution Checklist
1. **Inspect** the current available outputs to confirm if `preview_ready` and `print_ready` are already present.
2. **Install layout_ready** if not already ready (required for Preview).
3. **Install pdf_ready** if not already ready (required for Preview).
4. **Install preview_ready** after all prerequisites are confirmed.
5. **Install print_ready** after confirming Preview is ready.
6. **Submit installation** when both `preview_ready` and `print_ready` are present in `available_outputs`.

## Cautions
- Avoid installing components that are already ready or with missing prerequisites to prevent voiding the image.
- Use work units efficiently for required installations.
- Ensure all prerequisites are installed in the correct sequence (runtime → glyph → font → text → layout → pdf) before installing Preview.
- Submit only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.
- If any step fails, the image is voided, and the order ends immediately.
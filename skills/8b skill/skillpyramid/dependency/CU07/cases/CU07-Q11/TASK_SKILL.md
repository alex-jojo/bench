# Preview and Print Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install `preview_ready` and `print_ready` components when their prerequisites are already satisfied by the starting_stock, ensuring minimal work unit usage and correct installation order.

## Possible Strategies
1. Validate starting_stock contains all required prerequisites (font, glyph, layout, raster, runtime, text)
2. Install missing components in sequential order to satisfy dependencies for both Preview and Print
3. Submit installation when both required outputs are ready

## Retrieved Lessons
- **dependency-cu07-cu07-r12**: Preview requires sequential prerequisites (glyph → font → text → layout → raster → pdf → export)
- **dependency-cu07-cu07-r14**: Print requires export_ready as a prerequisite
- **dependency-cu07-cu07-r07**: Runtime readiness must be confirmed before sequential installation
- **dependency-cu07-cu07-r05**: Sequential installation workflow starts with glyph and progresses through all components

## Execution Checklist
1. **Verify starting_stock**: Confirm font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, screen_ready, text_ready are available
2. **Install missing components**:
   - Install `pdf` to produce `pdf_ready` (required for export_ready)
   - Install `export` to produce `export_ready` (required for print_ready)
3. **Install required outputs**:
   - Install `preview` to produce `preview_ready`
   - Install `print` to produce `print_ready`
4. **Submit installation** when both `preview_ready` and `print_ready` are available

## Cautions
- Work units are limited (11 available); ensure installation order avoids exceeding limits
- Do not install duplicate components - this voids the image
- Prerequisite checks must confirm all dependencies are present before installation
- Submission only occurs when both required outputs are explicitly available
- If any installation fails due to missing prerequisites, restart from the sequential installation step

Current observations and environment feedback always override this skill.
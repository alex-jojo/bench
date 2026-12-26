# Install Export and Preview Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to meet the target output requirements while managing work units and dependencies.

## Possible Strategies
1. **Verify Starting Stock**: Confirm that font_ready, glyph_ready, runtime_ready, and text_ready are available from starting_stock.
2. **Install Preview First**: Preview requires runtime_ready (already present) and may need screen_ready. Install screen_ready if required.
3. **Install Export**: Ensure no missing prerequisites for export_ready.
4. **Submit Installation**: Confirm both export_ready and preview_ready are in available_outputs before submission.

## Retrieved Lessons
- **Dependency Validation** (from dependency-cu04-cu04-r08): Ensure prerequisites like screen_ready are installed before preview.
- **Sequential Installation** (from dependency-cu04-cu04-r01): Install export_ready last after all dependencies.
- **Prerequisite Checks** (from dependency-cu04-cu04-r11): Install runtime, glyph, screen before preview if required.

## Execution Checklist
1. **Check Starting Stock**: Confirm font_ready, glyph_ready, runtime_ready, text_ready are available.
2. **Install screen_ready** (if missing and required for preview):
   - Use `install_screen` to produce `screen_ready`.
3. **Install preview_ready**:
   - Use `install_preview` to produce `preview_ready`.
4. **Install export_ready**:
   - Use `install_export` to produce `export_ready`.
5. **Submit Installation**:
   - Use `submit_installation` when both `export_ready` and `preview_ready` are in `available_outputs`.

## Cautions
- **Missing Prerequisites**: Installing preview without screen_ready will void the image.
- **Work Unit Limits**: Only 11 work units are available; prioritize essential installations.
- **Submission Requirements**: Submit only when both required outputs are explicitly listed in `available_outputs`.
- **Dependency Risks**: If export_ready fails due to missing prerequisites (e.g., raster_ready), re-evaluate installation order.

Current observations and environment feedback always override this skill.
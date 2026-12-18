# Install Export and Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation with font, glyph, runtime, and text components already available, ensuring all prerequisites are met before installation.

## Possible Strategies
1. Validate prerequisites for Export and Preview components using shared validation
2. Install missing components in dependency order
3. Submit when both target outputs are ready

## Retrieved Lessons
- Use prerequisite validation to prevent irreversible failures
- Install components in dependency order as per observed trajectories
- Monitor work units and remaining calls

## Execution Checklist
1. **Inspect** available_outputs to confirm starting components (font_ready, glyph_ready, runtime_ready, text_ready)
2. **Validate prerequisites** for preview_ready (requires screen_ready, runtime_ready, font_ready, glyph_ready, text_ready)
3. **Install screen_ready** via install_screen if not already available
4. **Validate prerequisites** for export_ready (requires text_ready, layout_ready, and others)
5. **Install export_ready** via install_export
6. **Install preview_ready** via install_preview
7. **Submit_installation** when both export_ready and preview_ready are confirmed

## Cautions
- Installing components with missing prerequisites will void the image
- Work units are limited (11 available)
- Ensure all dependencies are met before installation
- Monitor remaining calls (13 available)
Current observations and environment feedback always override this skill.
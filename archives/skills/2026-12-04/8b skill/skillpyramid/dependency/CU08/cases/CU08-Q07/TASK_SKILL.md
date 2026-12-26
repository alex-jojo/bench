# Install Export and Print with Text Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components with text-based prerequisites to meet the workstation readiness requirements.

## Possible Strategies
1. Install text readiness components first using the shared sequence
2. Install Export and Print components in parallel after text readiness is confirmed
3. Submit installation when both required outputs are available

## Retrieved Lessons
- Use the shared text installation sequence to ensure prerequisites are met
- Validate text readiness before attempting Export or Print installations
- Work units are limited (11 available), so optimize installation order
- Prerequisite validation must occur before installation to avoid irreversible failures

## Execution Checklist
1. [inspect] Verify starting_stock has no ready components
2. [install_runtime] Install runtime_ready (1 work unit)
3. [install_glyph] Install glyph_ready (1 work unit)
4. [install_font] Install font_ready (1 work unit)
5. [install_text] Install text_ready (1 work unit)
6. [install_layout] Install layout_ready (1 work unit)
7. [install_raster] Install raster_ready (1 work unit)
8. [install_export] Install export_ready (1 work unit)
9. [install_print] Install print_ready (1 work unit)
10. [inspect] Confirm export_ready AND print_ready in available_outputs
11. [submit_installation] Submit when both required outputs are ready

## Cautions
- Installing without text foundation will void the image
- Work units are limited (11 available), optimize installation order
- Prerequisite validation must occur before installation
- Do not install non-sequential components without voiding the image
- Submit only when both export_ready and print_ready are confirmed
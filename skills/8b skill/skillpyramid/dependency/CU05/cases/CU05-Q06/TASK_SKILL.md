# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components to meet the target output requirements while reusing existing base components.

## Possible Strategies
1. Verify starting_stock components (font_ready, glyph_ready, runtime_ready) are available
2. Install missing text component to satisfy prerequisites for target outputs
3. Install Export, Preview, and Print components in parallel where possible
4. Submit installation when all required outputs are confirmed

## Retrieved Lessons
- Use core-component-installation to ensure text_ready is available
- Install target components (export, preview, print) after base components
- Verify work unit availability before installation attempts

## Execution Checklist
1. **Inspect initial state**: Confirm font_ready, glyph_ready, runtime_ready are available
2. **Install text**: Execute `install_text` to create text_ready (consumes 1 work unit)
3. **Install export**: Execute `install_export` to create export_ready (consumes 1 work unit)
4. **Install preview**: Execute `install_preview` to create preview_ready (consumes 1 work unit)
5. **Install print**: Execute `install_print` to create print_ready (consumes 1 work unit)
6. **Submit installation**: Execute `submit_installation` when all three target outputs are confirmed

## Cautions
- Do not install already-ready components (font, glyph, runtime)
- Verify work units remain above zero before installation attempts
- Confirm all required outputs (export_ready, preview_ready, print_ready) are available before submission
- Maintain installation order to avoid voiding the image
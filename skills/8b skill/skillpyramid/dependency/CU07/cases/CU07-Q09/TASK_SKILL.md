# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components when Export is already available, ensuring all required outputs (export_ready, preview_ready, print_ready) are available before submission.

## Possible Strategies
1. Confirm Export is already available from starting_stock
2. Install Preview component using install_preview tool
3. Install Print component using install_print tool
4. Submit the image once all required outputs are confirmed

## Retrieved Lessons
- **runtime-glyph-installation**: Critical prerequisites (runtime_ready, glyph_ready) are already in starting_stock, eliminating the need for reinstallation
- **dependency-cu07-cu07-r13**: Print readiness requires raster_ready (already present) and follows sequential installation patterns
- **dependency-cu07-cu07-r01**: Export readiness follows similar sequential patterns but is already satisfied in starting_stock

## Execution Checklist
- [ ] Inspect available_outputs to confirm export_ready is present (from starting_stock)
- [ ] Verify preview_ready is not in available_outputs
- [ ] Execute install_preview to produce preview_ready
- [ ] Verify print_ready is not in available_outputs
- [ ] Execute install_print to produce print_ready
- [ ] Confirm all required outputs (export_ready, preview_ready, print_ready) are in available_outputs
- [ ] Submit_installation to finalize the work order

## Cautions
- Installing already available components (preview_ready/print_ready) will void the image
- Work units are limited (11 available); each installation consumes 1 unit
- Ensure all required outputs are confirmed before submission
- Do not reorder installation steps as prerequisites are already satisfied in starting_stock

Current observations and environment feedback always override this skill.
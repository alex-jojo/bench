# Install Export and Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components in a dependency-resolved order using sequential prerequisite validation, then submit when both target outputs are ready.

## Possible Strategies
1. Validate starting stock contains required prerequisites (font, glyph, runtime, text)
2. Install layout, raster, and pdf to satisfy Export prerequisites
3. Install Export component
4. Install Preview component after confirming all its prerequisites
5. Submit installation when both export_ready and preview_ready are achieved

## Retrieved Lessons
- Use sequential-prerequisite-installation for glyph → font → text → layout → raster → pdf → export sequence
- Validate layout_ready and export_ready before installing Preview
- Ensure no missing dependencies by inspecting available_outputs before each installation

## Execution Checklist
- [ ] Inspect available_outputs to confirm font_ready, glyph_ready, runtime_ready, text_ready are present
- [ ] Install layout to produce layout_ready (requires font_ready and text_ready)
- [ ] Install raster to produce raster_ready (requires layout_ready)
- [ ] Install pdf to produce pdf_ready (requires raster_ready)
- [ ] Install export to produce export_ready (requires pdf_ready)
- [ ] Inspect available_outputs to confirm layout_ready, raster_ready, pdf_ready, export_ready
- [ ] Install preview to produce preview_ready (requires layout_ready and export_ready)
- [ ] Submit_installation when export_ready AND preview_ready are in available_outputs

## Cautions
- Do not install components with missing prerequisites (e.g., layout before font/text)
- Verify available_outputs before each installation attempt
- Avoid exceeding work_units (11 available for 5 installation steps + 1 submit)
- If any installation fails, the image is void and must be restarted
- Submit only when both target outputs are confirmed ready
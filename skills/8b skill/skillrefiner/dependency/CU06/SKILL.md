---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **Standalone outputs** (e.g., font_ready, export_ready): Install directly without prerequisites. Submit when available.
- **Dependent outputs** (e.g., preview_ready): Install prerequisite layout_ready first, then install_preview.
- **Multi-component outputs** (e.g., text_ready): Install all required components (runtime_ready, glyph_ready, font_ready, text_ready) in any order. Submit when text_ready is available.
- **Conditional outputs** (e.g., print_ready): Install prerequisite raster_ready first, then install_print.
- **Avoid over-installation**: Do not install unrelated components (e.g., PDF, Screen) after achieving required_output, as this voids the image.
- **Check starting_stock**: If required_output is already present in starting_stock, submit immediately.

## Acceptance criteria
- Submission requires only the requested output (e.g., export_ready, layout_ready, pdf_ready, raster_ready) to be available.
- Prerequisites for dependent outputs (e.g., layout_ready for preview_ready) must be installed before the target component.
- Multi-component outputs (e.g., text_ready) require all listed components (runtime, glyph, font, text) to be installed.
- Installation order of independent components (e.g., runtime/glyph, preview/other) is legally allowed regardless of sequence.

## Terminal acceptance
- Submit when the required_output is available and no prerequisites are missing. No other components are required unless explicitly tied to the dependency chain.

## Key observations
- **Trace CU06-R01**: Submit after export_ready, ignoring other components. Confirms standalone output acceptance.
- **Trace CU06-R12**: Preview failed due to missing layout_ready. Confirms layout_ready is prerequisite for preview_ready.
- **Trace CU06-R19**: text_ready required runtime, glyph, font, and text components. Confirms multi-component dependencies.
- **Trace CU06-R16**: Installing unrelated components (raster) before required_output caused failure. Confirms over-installation voids the image.
- **Trace CU06-R03**: font_ready installed directly without prerequisites. Confirms standalone output validity.


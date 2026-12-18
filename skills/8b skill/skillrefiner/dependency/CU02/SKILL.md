---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules

### Export installation
Install Export only after runtime, glyph, font, text, layout, and pdf are installed in that order (CU02-R01). Export requires at least one of layout, text, or pdf components to be installed before it can be installed (CU02-R10).

### Screen installation
Install screen_ready only after layout_ready, raster_ready, and text_ready are installed (CU02-R18, CU02-R20).

### Print installation
Install print_ready only after raster_ready is installed (CU02-R16).

### Preview installation
Install preview_ready only after layout_ready or runtime_ready is installed (CU02-R06, CU02-R08).

### Font/text installation
Install font_ready or text_ready without requiring runtime or glyph (CU02-R03, CU02-R05).

### Glyph installation
Install glyph_ready without requiring runtime (CU02-R05).

### Layout installation
Install layout_ready only after runtime, glyph, font, text are installed in that order (CU02-R07, CU02-R17).

### PDF installation
Install pdf_ready only after runtime, glyph, font, text, layout are installed in that order (CU02-R09, CU02-R10).

### Submission
Submit only when the required_output is in available_outputs, with no enforced prerequisites between components (CU02-R03, CU02-R19). Submit when every requested output is ready.

## Prerequisites
- Export requires runtime, glyph, font, text, layout, and pdf installed sequentially.
- Screen requires layout, raster, and text installed.
- Print requires raster installed.
- Preview requires layout or runtime installed.
- Font/text can be installed independently.
- Glyph can be installed independently.
- Layout requires runtime, glyph, font, text installed sequentially.
- PDF requires runtime, glyph, font, text, layout installed sequentially.

## Acceptance
- Terminal acceptance requires required_output to be in available_outputs.
- Installation voids the image permanently if prerequisites are missing.
- Submit when all requested outputs are ready.

## Conflicts
- Export requires layout, text, or pdf (CU02-R10) but some traces show layout, text, and pdf as sequential prerequisites (CU02-R01). Resolved by requiring at least one of layout/text/pdf.
- Screen requires layout, raster, and text (CU02-R18, CU02-R20) despite claims of text alone sufficing (CU02-R10). Resolved by requiring all three.
- Print requires raster (CU02-R16) despite non-essential component claims (CU02-R08). Resolved by requiring raster.


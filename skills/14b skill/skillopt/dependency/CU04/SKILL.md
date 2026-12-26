

## Component Prerequisite Rules

- **install_preview** requires **layout_ready** in available_outputs
- **install_print** requires **raster_ready** in available_outputs
- **install_raster** requires **pdf_ready** in available_outputs
- **install_pdf** requires **export_ready** in available_outputs
- **install_export** requires **pdf_ready** in available_outputs
- **install_font** requires **runtime_ready** and **glyph_ready**
- **install_text** requires **font_ready** and **runtime_ready**
- **install_layout** requires **text_ready** and **runtime_ready**
- **install_screen** requires **runtime_ready** and **glyph_ready**
- **install_preview** requires **screen_ready** (and thus **runtime_ready** and **glyph_ready**)

## State Transition Constraints

1. Prerequisite check occurs before work unit consumption
2. Missing prerequisite voids image and ends order
3. Prerequisite validation applies to all install operations

**Resource Management Rule**
- Each installation consumes 1 work unit and 1 call.
- Submission consumes no work units or calls.
- Installing components with missing prerequisites permanently voids the image and ends the order.

**Installation Order Rule**: Follow this sequence: `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf` → `install_raster`. Do not install non-prerequisite components before the target.

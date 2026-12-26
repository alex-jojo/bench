

## Component Installation Dependencies

| Component       | Required Prerequisite         | Support Count | Source Type |
|-----------------|-------------------------------|---------------|-------------|
| install_export  | pdf_ready, layout_ready       | 4             | failure     |
| install_pdf     | layout_ready, text_ready      | 2             | failure     |
| install_preview | layout_ready, raster_ready    | 4             | failure     |
| install_screen  | runtime_ready, font_ready     | 4             | failure     |
| install_raster  | runtime_ready, glyph_ready, font_ready (required only for Screen/Preview/Print) | 4 | success |
| install_runtime | (none)                        | 8             | success     |
| install_glyph   | runtime_ready                 | 8             | success     |
| install_font    | runtime_ready, glyph_ready    | 8             | success     |
| install_text    | runtime_ready, glyph_ready, font_ready | 8 | success |
| install_layout  | runtime_ready, glyph_ready, font_ready, text_ready | 8 | success |
| install_export  | runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready | 4 | failure |

**Rule: Direct Installation of Required Output**
- Install the `required_output` component directly without prior installation of unrelated components (failure group). The core dependency chain (success group) must be followed: `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf` → `install_export`.

## Critical Submission Rule
- Submit immediately using `submit_installation` when `required_output` is in `available_outputs`. Installing additional components after achieving the target will trigger irreversible failures due to unmet prerequisites (failure group) and waste work units (success group).

## Order Optimization Principle
- Install only components necessary for `required_output` in the correct dependency order (success group). Installing unrelated components (e.g., glyph, font, text) before the target component (e.g., preview) voids the image (failure group).

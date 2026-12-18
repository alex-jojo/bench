---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Rules
- **Runtime must be installed first** (mandatory prerequisite for Glyph, Font, Text, Layout, PDF, Print, Raster, and Preview; evidenced by CU01-R01, CU01-R03, CU01-R05, CU01-R07, CU01-R09, CU01-R11, CU01-R13, CU01-R15, CU01-R17, CU01-R19).
- **Glyph requires Runtime** (evidenced by CU01-R03, CU01-R05, CU01-R15, CU01-R18, CU01-R20) and is a prerequisite for Font, Text, Raster, Layout, PDF, Print, and Preview.
- **Font requires Glyph and Runtime** (evidenced by CU01-R01, CU01-R03, CU01-R05, CU01-R07, CU01-R11, CU01-R13, CU01-R15, CU01-R17).
- **Text requires no prerequisites** (evidenced by CU01-R19) but is a prerequisite for Layout, PDF, Print, and Preview.
- **Raster requires Runtime and Glyph** (evidenced by CU01-R03, CU01-R05, CU01-R15, CU01-R16, CU01-R18) and is a prerequisite for Print.
- **Layout requires Text, Font, Glyph, and Runtime** (evidenced by CU01-R01, CU01-R07, CU01-R11, CU01-R13, CU01-R15, CU01-R17) and is a prerequisite for PDF, Export, and Preview.
- **PDF requires Layout** (evidenced by CU01-R01, CU01-R07, CU01-R09, CU01-R11, CU01-R13, CU01-R15, CU01-R17) and is a prerequisite for Export.
- **Export requires PDF and Layout** (evidenced by CU01-R01, CU01-R07, CU01-R09, CU01-R13, CU01-R15, CU01-R17) and is a prerequisite for no other components.
- **Print requires Raster, Runtime, and Glyph** (evidenced by CU01-R13, CU01-R16) and is a prerequisite for no other components.
- **Preview requires Layout** (evidenced by CU01-R12) and is a prerequisite for no other components.

## Installation sequence
1. Install `runtime_ready` first (no prerequisites).
2. Install `glyph_ready` after `runtime_ready` (mandatory prerequisite for Font, Text, Raster, Layout, PDF, Print, and Preview).
3. Install `font_ready` after `glyph_ready` and `runtime_ready` (mandatory prerequisite for Text, Layout, PDF, Print, and Preview).
4. Install `text_ready` independently (no prerequisites) or after `font_ready` and `glyph_ready` (mandatory prerequisite for Layout, PDF, Print, and Preview).
5. Install `raster_ready` after `runtime_ready` and `glyph_ready` (mandatory prerequisite for Print).
6. Install `layout_ready` after `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready` (mandatory prerequisite for PDF, Export, and Preview).
7. Install `pdf_ready` after `layout_ready` (mandatory prerequisite for Export).
8. Install `export_ready`, `print_ready`, or `preview_ready` after their respective prerequisites are met.

## Terminal acceptance
Submit when all requested outputs are ready. Submission fails if any required output is missing (evidenced by CU01-R02, CU01-R04, CU01-R06, CU01-R08, CU01-R10, CU01-R12, CU01-R14, CU01-R16, CU01-R18, CU01-R20).

## Exceptions and flexibility
- Independent components (e.g., `text_ready`) may be installed at any time after prerequisites are met.
- Components like `pdf_ready` or `preview_ready` may be installed before `export_ready` if their prerequisites are met (evidenced by CU01-R07, CU01-R09).
- `print_ready` requires `raster_ready`, `runtime_ready`, and `glyph_ready` (evidenced by CU01-R13, CU01-R16).

## Key observations
- "Runtime is a foundational component for multiple outputs" (CU01-R11, R13, R17).
- "Print requires runtime, glyph, and raster" (CU01-R13).
- "Text can be achieved independently" (CU01-R19).
- "Preview installation must have Layout installed" (CU01-R12).
- "PDF installation requires more than Glyph and Raster" (CU01-R10, R16).
- "Export requires PDF and Layout" (CU01-R01, R07, R09, R13, R15, R17).


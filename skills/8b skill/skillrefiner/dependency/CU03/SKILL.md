---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules

### Starting Stock
The initial image includes:
- runtime_ready (from starting_stock)
- All components in starting_stock are available before any installation steps.

### Required Output Dependencies
Install components in sequences that satisfy prerequisites for required outputs:
- **export_ready**: Requires layout_ready or text_ready (CU03-R02, CU03-R01)
- **print_ready**: Requires runtime_ready, glyph_ready, font_ready, raster_ready (CU03-R13, CU03-R14)
- **screen_ready**: Requires runtime_ready, glyph_ready, font_ready, and an additional unlisted prerequisite (CU03-R18, CU0101)
- **raster_ready**: Requires runtime_ready, glyph_ready, font_ready (CU03-R15, CU03-R16)
- **text_ready**: Requires runtime_ready, glyph_ready, font_ready (CU03-R19, CU03-R20)
- **pdf_ready**: Requires layout_ready (CU03-R10, CU03-R14)
- **preview_ready**: Requires layout_ready and additional unlisted components (CU03-R08, CU03-R12)

### Installation Sequence
Install components in an order that satisfies all prerequisites for required outputs. For example:
1. Install runtime_ready (foundation for most components)
2. Install glyph_ready and font_ready (prerequisites for text, raster, export, screen)
3. Install layout_ready (prerequisite for export, pdf, preview)
4. Install text_ready, raster_ready, or other components as needed

### Terminal Acceptance
Submit only when all requested outputs are available. Submission fails if any required output is missing (CU03-R04, CU03-R06, CU03-R12).

### Error Handling
- **Missing prerequisites**: Installation fails with 'missing_processing_prerequisite' if any required component is missing (CU03-R02, CU03-R10, CU03-R18)
- **Irreversible failures**: Installing a component that is already ready or missing prerequisites voids the image (CU03-R04, CU03-R06)

### Exceptions
- **font_ready**: Can be installed directly as required_output (CU03-R03)
- **raster_ready**: Can be installed independently of preview (CU03-R16)
- **preview_ready**: Requires components beyond layout_ready (CU03-R08, CU03-R12)

## Supported Exceptions
- **export_ready**: Can be installed after layout_ready or text_ready (CU03-R01)
- **screen_ready**: Requires additional components beyond font/glyph (CU0101)
- **pdf_ready**: Cannot be installed without layout_ready (CU03-R10)

## Unresolved Dependencies
- **preview_ready**: Exact prerequisites remain unresolved (CU03-R08, CU03-R12)
- **screen_ready**: Exact prerequisites remain unresolved (CU03-R18)

## Acceptance Requirements
- All required outputs must be present in available_outputs
- No irreversible failures occurred during installation
- Sufficient work units remain for submission (minimum 0)

## Tool Usage
Use the following tools in sequence:
1. install_runtime (for foundational components)
2. install_glyph and install_font (for text/raster/export/screen)
3. install_layout (for export/pdf/preview)
4. install_text, install_raster, or install_preview as needed
5. submit_installation when all required outputs are available


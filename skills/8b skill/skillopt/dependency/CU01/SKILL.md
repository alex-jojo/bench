

## Component Installation Rules

### Prerequisite Enforcement
- **Install only components required for `required_output`**. Installing unrelated components (e.g., `install_pdf` for `raster_ready`) triggers `missing_processing_prerequisite`.
- **All dependencies for `required_output` must be installed**. For example, `screen_ready` requires `font_ready`, `raster_ready`, and `runtime_ready` to be present before installation.

### Starting Stock Constraints
- **Do not install components already in `starting_stock`** (e.g., `runtime_ready`). Installing redundant components voids the image.
- **`release_candidates` limits installations**. Each component installation consumes one candidate, and only one candidate is available.

### Critical Dependencies
| Component        | Required Prerequisite |
|------------------|-----------------------|
| install_preview  | layout_ready          |
| install_export   | layout_ready          |
| install_pdf      | layout_ready          |
| install_print    | layout_ready          |
| install_font     | runtime_ready, glyph_ready |
| install_text     | font_ready, glyph_ready, runtime_ready |
| install_raster   | runtime_ready, glyph_ready |
| install_layout   | runtime_ready, glyph_ready, font_ready, text_ready |
| install_screen   | font_ready, text_ready, glyph_ready, runtime_ready |
| install_print    | raster_ready, glyph_ready, runtime_ready |

## Resource Usage
- Each install action consumes 1 work unit
- `submit_installation` requires all `required_output` components to be available

## Installation Prerequisite Rule
Before installing a component, all required prerequisites must be present in available_outputs. For example, installing_export requires layout_ready and text_ready to be available.

## Required Component Only Rule
Install only components specified in required_output. Installing unrelated components like pdf_ready when font_ready is the target causes unnecessary prerequisite failures.

## Redundant Installation Prevention
Do not install components already present in starting_stock or available_outputs. Installing runtime_ready again voids the image due to redundancy.

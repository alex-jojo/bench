

## Component Dependency Rules
- install_export requires `layout_ready`
- install_pdf requires `layout_ready` or `raster_ready`
- install_preview requires `screen_ready` and `text_ready`
- install_print requires `raster_ready`, `pdf_ready`, `layout_ready`, `font_ready`, `glyph_ready`, and `runtime_ready`
- install_text requires `font_ready` and `glyph_ready`
- install_font requires `glyph_ready` and `runtime_ready`
- install_glyph requires `runtime_ready`
- install_screen requires `font_ready` and `text_ready`
- install_runtime must be executed before any other component installation
- install_required_component must follow the sequence: runtime → glyph → font

## Dependency Rule: Component Installation Prerequisites
- **Operation**: install_*component*
- **Required Inputs**: `required_output` must be the only component installed unless explicitly stated as a prerequisite.
- **Acceptance Condition**: If any non-essential component is installed before the required_output, the installation of the required_output fails with 'missing_processing_prerequisite'.

## Resource Management
- Each installation consumes 1 work unit
- Work units decrease by 1 per installation step
- Submission ends the order and consumes 0 work units

## State Transitions
- install_{component} action sets {component}_ready in available_outputs
- submit_installation removes remaining_calls and ends the work_order
- Installing existing components or missing prerequisites causes immediate failure

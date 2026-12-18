

## Dependencies
- install_export requires install_layout (produces layout_ready) and install_text (produces text_ready)
- install_pdf requires install_layout (produces layout_ready) and install_text (produces text_ready)
- install_preview requires install_layout (produces layout_ready)
- install_screen requires install_layout (produces layout_ready) and runtime_ready, glyph_ready, font_ready, raster_ready
- install_print requires install_raster (produces raster_ready)
- install_layout requires install_text (produces text_ready)
- install_font requires runtime_ready and glyph_ready
- install_screen requires runtime_ready, glyph_ready, font_ready, raster_ready

## Dependency Rule

- **Operation**: `install_*` (any component)
- **Required Inputs**: `required_output` must be unmet
- **Produced Output**: component-specific (e.g., `raster_ready`)
- **Acceptance Condition**: `required_output` is not yet in `available_outputs` and the installation is the only action needed to fulfill the task.

## Installation Order
- Install prerequisite components (Runtime, Glyph, Font, Text, Layout/Raster) before required_output.
- Required_output must be final installation step before submission.

## Ordered Decisions
- install_runtime must precede install_glyph, install_glyph precedes install_font, install_font precedes install_text, and install_text precedes install_layout/install_raster.
- Default sequence: runtime → glyph → font → text → layout/raster if prerequisites unmet.

## Resource Effects
- Each install_* action consumes 1 work_unit
- submit_installation has no resource cost
- Work units decrease by 1 per installation action

## State Transitions

- Installing Export/PDF without layout_ready or text_ready triggers irreversible failure
- Installing Preview/Screen without layout_ready triggers irreversible failure
- Installing Print without raster_ready triggers irreversible failure
- Available_outputs must include layout_ready and text_ready before installing Export/PDF
- Available_outputs must include layout_ready before installing Preview/Screen
- Available_outputs must include raster_ready before installing Print
- `required_output` remains unmet until final submission
- install_* actions add component outputs to available_outputs
- submit_installation ends order when required_output is available

## Dependencies
- install_screen requires runtime_ready, glyph_ready, font_ready, and raster_ready
- install_font requires runtime_ready and glyph_ready
- install_print requires runtime_ready, glyph_ready, font_ready, and raster_ready
- submit_installation requires required_output in available_outputs

## State Transitions
- install_* actions add component outputs to available_outputs
- submit_installation ends order when required_output is available

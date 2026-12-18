

## Component Dependencies

Ordered decisions:
- install_export requires layout_ready and print_ready
- install_pdf requires layout_ready and raster_ready
- install_preview requires runtime_ready and text_ready
- install_print requires runtime_ready, text_ready, font_ready, and glyph_ready
- install_raster requires runtime_ready and text_ready
- install_font requires runtime_ready
- install_glyph requires runtime_ready
- install_text requires runtime_ready, font_ready, glyph_ready
- install_layout requires runtime_ready, text_ready, font_ready, glyph_ready
- install_raster requires runtime_ready, layout_ready, text_ready, font_ready, glyph_ready

State transitions:
- Installing any component voids the image if prerequisites (listed in dependencies) are missing
- Available_outputs must include all prerequisite components before installation
- Installing unrelated components voids the image and ends the order

## Installation Order
- install_runtime must be the first action
- Install components in this sequence: runtime → glyph → font → text → required_output
- Submit_installation only when required_output is in available_outputs

**Ordered decisions**: Install required component directly after its prerequisites. If no prerequisites, install required component immediately. Do not install unrelated components.

## State Transition: Installation Cost
- install_* actions consume 1 work_unit and reduce remaining_calls by 1
- submit_installation costs 0 work_units and ends the order

**Dependencies**: For task `required_output="X_ready"`, install `install_X` tool. Prerequisites for `install_X` must be installed before `install_X` (e.g., install_font before install_text).

## Submission Condition
- submit_installation is valid only when required_output is in available_outputs
- submission ends the order with task_success: true

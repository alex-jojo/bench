

## Component Installation Dependencies

| Component          | Required Outputs                     |
|--------------------|--------------------------------------|
| install_export     | layout_ready                         |
| install_text       | font_ready                           |
| install_preview    | layout_ready, print_ready           |
| install_print      | raster_ready, layout_ready          |
| install_raster     | layout_ready                         |
| install_pdf        | screen_ready                         |
| install_screen     | text_ready, layout_ready            |
| install_layout     | text_ready                           |

**Prerequisite Check**: Before installing any component, verify all required dependencies are present in available_outputs. Missing prerequisites trigger irreversible failure.

## Submit Condition
When `submit_installation` is called, the `required_output` must be in `available_outputs`.

## Installation Effects
Each `install_xxx` action produces its named output (e.g., `install_runtime` → `runtime_ready`).

## Work Unit Cost
Every `install_xxx` action consumes 1 work unit from `resources.work_units`.

## Invalid Installation
Installing a component already in `available_outputs` voids the image and ends the order immediately.

## Ordered Installation Sequence
1. install_runtime must precede install_glyph
2. install_glyph must precede install_font
3. install_font must precede required_component_install

## Component Dependencies
- install_runtime requires work_units > 0
- install_glyph requires work_units > 0 and runtime_ready
- install_font requires work_units > 0 and [glyph_ready, runtime_ready]
- required_component_install requires work_units > 0 and all prerequisites

## State Transitions
- install_runtime adds runtime_ready, reduces work_units by 1
- install_glyph adds glyph_ready, reduces work_units by 1
- install_font adds font_ready, reduces work_units by 1
- required_component_install adds [required_output], reduces work_units by 1
- submit_installation requires required_output in available_outputs

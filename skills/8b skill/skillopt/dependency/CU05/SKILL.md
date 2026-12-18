

## Component Dependencies
| Component         | Required Prerequisites         |
|------------------|-------------------------------|
| install_export    | layout_ready                   |
| install_font      | glyph_ready, runtime_ready     |
| install_pdf       | layout_ready                   |
| install_preview   | layout_ready                   |
| install_print     | layout_ready                   |
| install_screen    | layout_ready                   |
| All Components   | runtime_ready (starting_stock) |

## Installation Order (Precedence)
1. install_runtime
2. install_glyph
3. install_font
4. install_text
5. install_raster
6. install_layout
7. required_output_install
8. submit_installation

## Installation Constraints
- **Required Output Rule**: Only components explicitly listed in `required_output` can be installed. Installing unrelated components voids the image.
- **Prerequisite Rule**: All component prerequisites (e.g., layout_ready, glyph_ready) must be in `available_outputs` before installation.
- **Void Condition**: Missing prerequisites or installing unnecessary components permanently voids the image and ends the order.
- **Work Units**: Each install_* action costs 1 work unit. Submit_installation costs 0 work units.

## Dependencies Details
- install_glyph requires install_runtime
- install_font requires install_glyph
- install_text requires install_font
- install_raster requires install_runtime, install_glyph, install_font, install_text
- install_layout requires install_runtime, install_glyph, install_font, install_text
- required_output_install requires install_layout
- submit_installation requires required_output in available_outputs

## State Transitions
- install_runtime adds runtime_ready
- install_glyph adds glyph_ready
- install_font adds font_ready
- install_text adds text_ready
- install_raster adds raster_ready
- install_layout adds layout_ready
- required_output_install adds pdf_ready/export_ready
- submit_installation ends order with publication_accepted

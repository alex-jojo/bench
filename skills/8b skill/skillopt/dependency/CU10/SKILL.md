

## Component Installation Rule

**Selection**: Only install components that are prerequisites for the required_output. Installing any other component will void the image.

**Dependencies**: For each required_output, the following must be true:
- `raster_ready` requires `text_ready` and `layout_ready`
- `layout_ready` requires `font_ready` and `glyph_ready`
- `glyph_ready` requires `runtime_ready`
- `screen_ready` requires `font_ready` and `glyph_ready`

**State Transition**: When installing a component, verify it is a prerequisite for the required_output. If not, the installation voids the image and ends the order.

## Installation Order
1. install_runtime (mandatory first step)
2. install_glyph (requires runtime_ready)
3. install_font (requires glyph_ready and runtime_ready)
4. install_text (requires font_ready, glyph_ready, runtime_ready)
5. install_raster (requires text_ready, font_ready, glyph_ready, runtime_ready)
6. install_layout (requires font_ready, glyph_ready, runtime_ready)
7. required_output (last step based on task parameters)

## Component Dependencies
| Component       | Prerequisites                     |
|----------------|----------------------------------|
| install_glyph   | runtime_ready                    |
| install_font    | runtime_ready, glyph_ready       |
| install_text    | runtime_ready, glyph_ready, font_ready |
| install_raster  | runtime_ready, glyph_ready, font_ready, text_ready |
| install_layout  | runtime_ready, glyph_ready, font_ready |
| submit_installation | required_output in available_outputs |

## Prerequisite Rule

**Condition:** To install a component, all its prerequisite components must be installed first.

**Effect:** If any prerequisite component is missing, the installation of the target component fails with `missing_processing_prerequisite`.

**Example:** Installing `preview_ready` requires `layout_ready`, `text_ready`, and `font_ready` to be installed first.

## Validation Rules
- install_runtime must precede all other installations
- install_glyph must precede install_font
- required_output installation must occur after all dependencies
- submit_installation is valid only when required_output is in available_outputs
- Work units decrease by 1 per installation step
- Installation of already-ready components or missing prerequisites voids the image

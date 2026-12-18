

## Component Installation Rule

**Ordered decisions**: Install only the tool that produces the required_output. If the required_output is `raster_ready`, use `install_raster`. If it is `layout_ready`, use `install_layout`, and so on. Installing any other component (e.g., `install_print`, `install_preview`) permanently voids the image and ends the order.

**Dependencies**: Each installation tool (e.g., `install_raster`) requires the `runtime_ready` component from starting_stock. No other prerequisites are allowed. The `submit_installation` tool can only be used when the required_output is present in `available_outputs`.

## Component Installation Prerequisites

- **install_preview** requires `layout_ready`, `text_ready`, and `font_ready` to be present in available_outputs.
- **install_screen** requires `layout_ready` to be present in available_outputs.
- **install_pdf** requires `layout_ready` and `raster_ready` to be present in available_outputs.
- **install_print** requires `layout_ready`, `text_ready`, `font_ready`, and `raster_ready` to be present in available_outputs.

## Installation Constraints
- Only install components required for required_output
- Avoid installing non-essential components after required_output is achieved

## Installation Order
- install_runtime must precede install_glyph
- install_glyph must precede install_font
- install_font must precede install_text
- install_text must precede install_layout
- install_layout must precede required_output installation
- install_runtime is a prerequisite for all component installations

## Submission Condition
- submit_installation is valid only when required_output is in available_outputs
- This ends the order and validates the task

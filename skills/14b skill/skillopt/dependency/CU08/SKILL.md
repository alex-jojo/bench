

## Component Installation Dependencies

- **Runtime** must be installed first as a base prerequisite for all other components.
- **Glyph** must precede **Font** installation.
- **Font** must precede **Text** installation.
- **Text** is required before installing **Screen**, **Preview**, or **Print**.
- **Screen** must be installed before **Preview**.
- **Layout** and **Raster** must be installed before **Print**.

## Installation Dependency Rules

- **Dependencies Rule**: `install_text` requires `font_ready`, `glyph_ready`, and `runtime_ready` to be present in `available_outputs` before execution.
- **Dependencies Rule**: `install_layout` requires `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready` to be present in `available_outputs` before execution.
- **Dependencies Rule**: `install_raster` requires `layout_ready`, `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready` to be present in `available_outputs` before execution.
- **Dependencies Rule**: `install_pdf` requires `layout_ready` and `raster_ready` to be present in `available_outputs` before execution.
- **Dependencies Rule**: `install_preview` requires `layout_ready` to be present in `available_outputs` before execution.
- **Dependencies Rule**: `install_print` requires `screen_ready` to be present in `available_outputs` before execution.
- **Dependencies Rule**: `install_export` requires `preview_ready` to be present in `available_outputs` before execution.
- **Dependencies Rule**: `install_screen` requires `layout_ready` to be present in `available_outputs` before execution.

## Submission & State Rules

- **Submission Rule**: `submit_installation` must be called only when `required_output` is explicitly listed in `available_outputs`.
- **Dependencies**: Each installation tool (e.g., `install_runtime`) requires that its produced output (e.g., `runtime_ready`) is not in `available_outputs` before execution. Installing a component already present in `available_outputs` permanently voids the image.
- **State Transitions**: Installing a component (e.g., `install_runtime`) adds its produced output (e.g., `runtime_ready`) to `available_outputs` if not already present. Work units decrease by 1 per installation, but submission costs zero.

## Ordered Installation Principle

- **Ordered Decisions**: Install all components not in `starting_stock` in any order, but ensure `required_output` is installed last. This guarantees `required_output` is present for submission without voiding the image.

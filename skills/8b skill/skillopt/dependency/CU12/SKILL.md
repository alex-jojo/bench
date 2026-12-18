

## Prerequisite Enforcement

- **Installation Order**: Before installing a component, all required prerequisites must be present in `available_outputs`. For example, installing `export_ready` requires `layout_ready` and `raster_ready` to be installed first. This prevents invalid actions like installing `export_ready` without its dependencies.

- **Dependencies**: To install a component, all required prerequisites must be present in `available_outputs`. The installation operation is only valid if the component's prerequisites are fully satisfied. If any prerequisite is missing, the installation voids the image and ends the order.

- **State transitions**: Installing a component (e.g., install_preview) can only proceed if all prerequisites (e.g., layout_ready, text_ready) are in `available_outputs`. If prerequisites are missing, the installation action results in a `candidate_void` state with irreversible failure.

- **Ordered decisions**: Before installing a component, check if all required prerequisites are in `available_outputs`. If any prerequisite is missing, the installation must be delayed until those components are installed. The required_output can only be installed after all dependencies are met.

- **Selection**: For components requiring prerequisites (e.g., preview_ready), prioritize installing prerequisite components (e.g., layout_ready, text_ready) before attempting the target installation. The installation tool for the target component is only valid when all dependencies are satisfied.

## Dependencies
- **install_runtime** requires no prior steps and unlocks all subsequent components.
- **install_glyph** requires **install_runtime** and unlocks **install_font** and **install_text**.
- **install_font** requires **install_glyph** and unlocks **install_text**, **install_layout**, and **install_print**.
- **install_text** requires **install_font** and unlocks **install_raster**, **install_screen**, and **install_preview**.
- **install_layout** requires **install_font** and unlocks **install_raster** and **install_print**.
- **install_raster** requires **install_text** or **install_layout** and unlocks **install_screen**, **install_preview**, and **install_print**.
- **install_screen** requires **install_raster**, **install_text**, **install_font**, **install_glyph**, and **install_runtime**.
- **install_preview** requires **install_screen**, **install_raster**, **install_text**, **install_font**, **install_glyph**, and **install_runtime**.
- **install_print** requires **install_raster**, **install_text**, **install_font**, **install_glyph**, and **install_runtime**.

## State Transitions
- **install_runtime** adds `runtime_ready` to available_outputs.
- **install_glyph** adds `glyph_ready` after `runtime_ready`.
- **install_font** adds `font_ready` after `glyph_ready`.
- **install_text** adds `text_ready` after `font_ready`.
- **install_layout** adds `layout_ready` after `font_ready`.
- **install_raster** adds `raster_ready` after `text_ready` or `layout_ready`.
- **install_screen** adds `screen_ready` after `raster_ready`, `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready`.
- **install_preview** adds `preview_ready` after `screen_ready`, `raster_ready`, `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready`.
- **install_print** adds `print_ready` after `raster_ready`, `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready`.
- **submit_installation** requires required_output (e.g., `screen_ready`, `preview_ready`, `print_ready`, `font_ready`, `layout_ready`, `raster_ready`) to be in available_outputs.

## Component Installation Rules

### Required Output Constraint
- **Install only the required_output**. Any attempt to install additional components (e.g., preview/print/screen) is invalid and triggers `missing_processing_prerequisite`.

### Prerequisite Enforcement
- **Prerequisites for required_output must be fully installed** before attempting to install it. Installing non-required components is prohibited regardless of prerequisites.

### Work Unit Management
- **Each installation action consumes 1 work unit**. Ensure sufficient work_units (>=1) before initiating installations.

### Submission Condition
- **Submit only when the required_output is ready**. Installing unrelated components voids the image and ends the order prematurely.

Ordered decisions: install runtime → glyph → font → text/layout → raster → screen/preview/print. Submit_installation is executed when required_output is in available_outputs.



**Component Installation Dependencies**
- `install_runtime`: No prerequisites. Produces `runtime_ready` (universal prerequisite for all components)
- `install_glyph`: Requires `runtime_ready`. Produces `glyph_ready` (prerequisite for font, text, raster, screen, preview)
- `install_font`: Requires `runtime_ready` + `glyph_ready`. Produces `font_ready` (prerequisite for text, screen, preview)
- `install_text`: Requires `font_ready` + `glyph_ready`. Produces `text_ready` (prerequisite for layout, screen, preview)
- `install_layout`: Requires `text_ready`. Produces `layout_ready` (prerequisite for pdf)
- `install_pdf`: Requires `layout_ready` + `raster_ready`. Produces `pdf_ready` (prerequisite for export)
- `install_export`: Requires `pdf_ready`. Produces `export_ready`
- `install_screen`: Requires `runtime_ready` + `glyph_ready` + `font_ready` + `text_ready`. Produces `screen_ready` (prerequisite for preview)
- `install_preview`: Requires `runtime_ready` + `glyph_ready` + `font_ready` + `text_ready` + `screen_ready`. Produces `preview_ready`
- `install_print`: Requires `runtime_ready` + `glyph_ready` + `raster_ready`. Produces `print_ready`

**Submission Rule**
- `submit_installation` is valid only when `required_output` is in `available_outputs`.

**Resource Cost**
- Each install operation consumes 1 work unit and adds its output to `available_outputs`. Attempting to install already-ready components or installing without prerequisites permanently voids the image.

**State Transition Rule**: When installing a component, check if all prerequisites (defined by the component's dependency chain) are present in available_outputs. If any prerequisite is missing, the installation attempt permanently voids the image and ends the order.

**Dependency Rule**: Install only components directly required for the target output and their prerequisites. Installing unrelated components introduces unmet dependencies that void the image.

**Ordered Decision**: If a component is not part of the required_output's dependency chain, its installation is prohibited unless explicitly required by the target output's prerequisites.

**Selection Constraint**: Only select installation actions that are part of the required_output's dependency graph. Non-essential components must not be installed unless they are prerequisites for the required_output.

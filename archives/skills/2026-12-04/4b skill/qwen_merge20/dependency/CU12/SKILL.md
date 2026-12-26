

```markdown
# CU12 Skill: Installation and Submission Procedure

## Application Procedure
To achieve the required output, follow this sequence of actions:

1. **Inspect** the current image to confirm available outputs and remaining resources.
2. **Install components** in the order specified by the trajectory, ensuring all prerequisites are met:
   - For `export_ready`: `install_runtime`, `install_glyph`, `install_font`, `install_layout`, `install_pdf`, `install_export`
   - For `font_ready`: `install_runtime`, `install_glyph`, `install_font`
   - For `text_ready`: `install_runtime`, `install_glyph`, `install_font`, `install_text`
   - For `preview_ready`: `install_layout`, `install_preview`
   - For `print_ready`: `install_layout`, `install_text`, `install_print`
   - For `screen_ready`: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_raster`, `install_screen`
   - For `raster_ready`: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_raster`
3. **Submit** the installation when all required outputs are ready.

## Conditional Rules
- **Prerequisite Check**: Before installing a component, ensure all required prerequisites are already installed. If any are missing, the installation voids the image.
- **Single-Use Installation**: Installing a component that is already ready or with missing prerequisites permanently voids the image.
- **Order Dependency**: Install components in the sequence specified by the trajectory. Deviating from this order may result in failure if dependencies are not met.
- **Submission**: Submit only when all requested outputs (e.g., `export_ready`, `font_ready`, etc.) are present in `available_outputs`.

## Resolved Cases
- **export_ready**: Achieved by installing `runtime`, `glyph`, `font`, `layout`, `pdf`, then `export` in sequence.
- **font_ready**: Achieved by installing `runtime` and `glyph` before `font`.
- **text_ready**: Achieved by installing `runtime`, `glyph`, `font`, then `text`.
- **preview_ready**: Achieved by installing `layout` before `preview`.
- **print_ready**: Achieved by installing `layout` and `text` before `print`.
- **screen_ready**: Achieved by installing `runtime`, `glyph`, `font`, `text`, `raster`, then `screen`.
- **raster_ready**: Achieved by installing `runtime`, `glyph`, `font`, `text`, then `raster`.

## Unresolved Cases
- **export_ready**: The dependency chain is inferred from the trajectory but not explicitly stated. Alternative sequences (e.g., `install_pdf` before `install_layout`) may also work.
- **print_ready**: The missing prerequisite is not explicitly identified. It could depend on `layout_ready`, `text_ready`, or an unstated component.
- **preview_ready**: The missing prerequisite is not explicitly documented. It may depend on `layout_ready` or another component not listed.
- **screen_ready**: The dependency on `raster_ready` is not explicitly confirmed. The trajectory assumes it is required, but this may not be universally applicable.
- **install_export**: The trajectory confirms that `runtime`, `glyph`, `font`, `layout`, and `pdf` are prerequisites, but the exact dependency chain is not explicitly stated.

## Notes
- **Work Units**: Each installation consumes one work unit. Ensure sufficient units are available before proceeding.
- **Submission**: Submit only when all required outputs are ready. Submitting prematurely may result in failure.
- **Failure Handling**: If an installation fails due to a missing prerequisite, the image is voided. No further actions are allowed.
- **Reordering**: Independent installations (e.g., `install_font` and `install_glyph`) can be reordered, but the trajectory’s success depends on the specified sequence.

This skill synthesizes the observed dependencies and sequences from the trajectory while preserving unresolved cases and conflicting rules.
```
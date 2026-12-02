

```markdown
# Skill: CU08 Installation Workflow

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to confirm available outputs and starting stock (e.g., `runtime_ready`).
2. **Install Components in Required Order**: Follow the sequence `glyph`, `font`, `text`, `layout`, `raster`, `pdf`, and finally `export` to ensure all prerequisites are met before `export_ready`.
3. **Reuse Supplied Outputs**: Utilize `runtime_ready` and other pre-installed components where applicable.
4. **Submit When Ready**: Use `submit_installation` only after all required outputs (`export_ready`, `pdf_ready`, etc.) are confirmed as ready.

## Conditional Rules
- **Prerequisite Check**: 
  - `export_ready` requires `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `raster_ready`, and `pdf_ready` to be installed first. Missing any voids the image.
  - `pdf_ready` may depend on `layout_ready` or `export_ready` (unconfirmed in trajectory).
  - `preview_ready` requires `layout_ready` (unconfirmed in trajectory).
  - `print_ready` requires `layout_ready` (confirmed in trajectory).
  - `screen_ready` requires `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready` (confirmed in trajectory).
  - `text_ready` requires `glyph_ready`, `font_ready`, and `runtime_ready` (confirmed in trajectory).

- **Single-Use Installation**:
  - Installing a component already ready or missing prerequisites voids the image.
  - Installing non-target components (e.g., `raster`, `pdf`) without dependencies invalidates the work order.

- **Order Flexibility**:
  - Independent installations can be reordered, but the trajectory confirms that `export_ready` and `print_ready` depend on a specific sequence.
  - `font_ready` and `glyph_ready` can be installed independently (unconfirmed in trajectory).

- **Submission**:
  - Submit only when all requested outputs (e.g., `export_ready`) are confirmed as ready.
  - Failed installations (e.g., `install_print` without `layout_ready`) end the order immediately.

## Resolved Cases
- **`export_ready`**: Must be installed last, after all prior components (`glyph`, `font`, `text`, `layout`, `raster`, `pdf`).
- **`pdf_ready`**: Can be installed directly (R09) or requires `layout_ready` (R10).
- **`preview_ready`**: Requires `layout_ready` (R12).
- **`print_ready`**: Requires `layout_ready` (R14).
- **`screen_ready`**: Requires `glyph`, `font`, `text`, and `runtime` (R17).
- **`text_ready`**: Requires `glyph`, `font`, and `runtime` (R19).

## Unresolved Cases
- **`pdf_ready`**: Whether it depends on `layout_ready` or `export_ready` is unconfirmed.
- **`preview_ready`**: Whether `layout_ready` is the sole prerequisite is untested.
- **`print_ready`**: Whether `layout_ready` is the only required component is unconfirmed.
- **`screen_ready`**: Whether `layout_ready` or other components are required is untested.
- **`text_ready`**: Whether `runtime_ready` is strictly required is unconfirmed.

## Notes
- Install only components needed for the required output (e.g., `export_ready`).
- Avoid installing unrelated components (e.g., `raster`) that may trigger invalid prerequisites.
- The trajectory confirms that the sequence `glyph`, `font`, `text`, `layout`, `raster`, `pdf`, `export` reliably achieves `export_ready` when all prerequisites are met.
- Failed installations (e.g., `install_print` without `layout_ready`) end the order immediately, regardless of other outputs.
```
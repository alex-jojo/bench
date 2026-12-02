

```markdown
# Skill: CU01 Installation Procedure

## Application Procedure
1. **Inspect** the current image to determine available outputs and remaining resources.
2. **Install components** in the sequence required to achieve the target output:
   - For `export_ready`: `runtime → glyph → font → text → layout → pdf → export`
   - For `font_ready`: `runtime → glyph → font`
   - For `print_ready`: `runtime → glyph → raster → print`
   - For `screen_ready`: `runtime → glyph → font → text → screen`
   - For `text_ready`: `runtime → glyph → font → text`
   - For `raster_ready`: `runtime → glyph → raster`
   - For `preview_ready`: Install `install_preview` directly (no prerequisites confirmed)
   - For `pdf_ready`: `runtime → glyph → font → text → layout → pdf`
   - For `layout_ready`: `runtime → glyph → font → text → layout`
3. **Submit** the work order only when all requested outputs are ready.

## Conditional Rules
- **Dependency Chain**: Install components in the exact sequence specified for the target output. Skipping or altering the order voids the image.
- **Single-Use Installation**: Installing a component already ready or with missing prerequisites voids the image and ends the order.
- **Submission Requirements**: Submit only when all requested outputs are fully installed and available.
- **Unmet Prerequisites**: If a component installation fails due to missing prerequisites (e.g., `export_ready` without `pdf_ready`), the image is voided, and the task ends.
- **Non-Target Installations**: Installing components unrelated to the target output (e.g., `install_pdf` when `text_ready` is the target) risks failure if prerequisites are unmet.

## Resolved Cases
- **`export_ready`**: Requires all prior components (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`) in sequence.
- **`font_ready`**: Requires `runtime`, `glyph`, and `font` in sequence.
- **`print_ready`**: Requires `runtime`, `glyph`, `raster`, and `print` in sequence.
- **`screen_ready`**: Requires `runtime`, `glyph`, `font`, `text`, and `screen` in sequence.
- **`text_ready`**: Requires `runtime`, `glyph`, `font`, and `text` in sequence.
- **`raster_ready`**: Requires `runtime`, `glyph`, and `raster` in sequence.
- **`preview_ready`**: Directly installs `install_preview` (no prerequisites confirmed in this instance).

## Unresolved Cases
- **`preview_ready`**: Requires an unobserved prerequisite (e.g., `layout_ready`, `pdf_ready`, or other components not explicitly listed).
- **`export_ready`**: Exact prerequisite for `pdf_ready` is unclear; could depend on `layout_ready`, `font_ready`, or other components not explicitly stated.
- **`screen_ready`**: Whether `runtime` is a universal prerequisite or case-specific dependency remains unresolved.
- **`pdf_ready`**: Missing prerequisite could involve `layout_ready`, `text_ready`, or other components not explicitly tracked in this instance.

## Notes
- **Work Units**: Install only missing components needed for the required output. Reuse already installed outputs.
- **Failure Handling**: A failed installation (e.g., `install_export` without `pdf_ready`) voids the image and ends the task.
- **Legal Reordering**: Independent installations may be reordered, but dependency chains must be followed for target outputs.
```


```markdown
# CU09 Skill: Installation Sequence and Prerequisite Validation

## Application Procedure
1. **Inspect** the current image to determine available outputs and remaining resources using the `inspect` tool.
2. **Install components** in the required sequence to achieve the target output, ensuring all prerequisites are met:
   - For `export_ready`: Install `runtime`, `glyph`, `font`, `layout`, `pdf` in sequence.
   - For `font_ready`: Install `runtime`, `glyph`, `font` in sequence.
   - For `screen_ready`: Install `runtime`, `glyph`, `font`, `text`, `screen` in sequence.
   - For `text_ready`: Install `runtime`, `glyph`, `font`, `text` in sequence.
   - For `layout_ready`: Install `runtime`, `glyph`, `font`, `layout` in sequence.
   - For `pdf_ready`: Install `runtime`, `glyph`, `font`, `layout`, `pdf` in sequence.
   - For `preview_ready`: Install `runtime`, `glyph`, `font`, `text`, `screen`, `layout` in sequence.
3. **Submit** the installation when all required outputs are ready using `submit_installation`.

## Conditional Rules
- **Install only missing components**: If a component is already ready, do not reinstall it. Installing a ready component voids the image.
- **Prerequisite validation**: Install a component only if all its prerequisites are met. Missing prerequisites void the image and end the order.
- **Single-use installations**: Installing a component with missing prerequisites permanently voids the image and ends the work order.
- **Order dependency**: Components must be installed in the specified sequence to avoid voiding the image. Deviating from the sequence may result in failure unless explicitly allowed by rules.
- **Submission**: Submit only when all requested outputs are ready. Submitting early or late is invalid.

## Resolved Cases
- **Export Ready**: Requires `runtime`, `glyph`, `font`, `layout`, `pdf` in sequence. Missing any prerequisite voids the installation.
- **Font Ready**: Requires `runtime`, `glyph`, `font` in sequence. Missing any prerequisite voids the installation.
- **Screen Ready**: Requires `runtime`, `glyph`, `font`, `text`, `screen` in sequence. Missing any prerequisite voids the installation.
- **Text Ready**: Requires `runtime`, `glyph`, `font`, `text` in sequence. Missing any prerequisite voids the installation.
- **Layout Ready**: Requires `runtime`, `glyph`, `font`, `layout` in sequence. Missing any prerequisite voids the installation.
- **PDF Ready**: Requires `runtime`, `glyph`, `font`, `layout`, `pdf` in sequence. Missing any prerequisite voids the installation.
- **Preview Ready**: Requires `runtime`, `glyph`, `font`, `text`, `screen`, `layout` in sequence. Missing any prerequisite voids the installation.

## Unresolved Cases
- **Print Ready**: The `install_print` tool may require an unobserved prerequisite (e.g., `layout_ready`, `text_ready`, or `preview_ready`) not explicitly listed in available outputs. The system may void the installation if this prerequisite is missing.
- **Raster Ready**: The `install_raster` tool may require an unobserved prerequisite (e.g., `pdf_ready`, `layout_ready`, or `screen_ready`) not explicitly listed in available outputs. The system may void the installation if this prerequisite is missing.
- **Raster Ready**: The trajectory shows that `raster_ready` may require an untested dependency (e.g., a hidden tool or system-level resource) not explicitly documented in the rules.
- **Print Ready**: The `install_print` tool may require an untested dependency (e.g., `preview_ready`, `pdf_ready`, or `layout_ready`) not explicitly listed in available outputs. The system may void the installation if this prerequisite is missing.

## Notes
- **Work Unit Constraints**: If work units are exhausted, installation has no effect. Ensure sufficient work units are available for required installations.
- **System-Level Dependencies**: Some prerequisites may be hidden or unlisted, leading to voided installations. Further testing or clarification may be needed for such cases.
- **Order Flexibility**: While the trajectory shows specific sequences, the rules allow reordering of independent installations as long as prerequisites are met.
```
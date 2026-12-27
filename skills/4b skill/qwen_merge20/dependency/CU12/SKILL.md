

```markdown
# Skill: CU12 Installation Sequence and Dependency Management

## Application Procedure

1. **Inspect Available Outputs**  
   Use `inspect` to verify current `available_outputs` and `remaining_resources`. Confirm that all required outputs (e.g., `export_ready`, `font_ready`, `glyph_ready`, etc.) are not yet ready.

2. **Install Prerequisites in Order**  
   Follow the sequence:  
   - `install_runtime`  
   - `install_glyph`  
   - `install_font`  
   - `install_text`  
   - `install_layout`  
   - `install_pdf`  
   - `install_export`  
   - `install_preview`  
   - `install_print`  
   - `install_raster`  
   - `install_screen`  

   **Note:** Install components only if they are not already ready. Reuse existing outputs like `runtime_ready` (starting stock) to avoid voiding the image.

3. **Submit When All Required Outputs Are Ready**  
   Use `submit_installation` only after all requested outputs (e.g., `export_ready`, `font_ready`, `glyph_ready`, etc.) are confirmed in `available_outputs`.

---

## Conditional Rules

### 1. Prerequisite Installation
- **Rule:** Install a component only after all its prerequisites are installed.  
  - `export_ready` requires `pdf_ready`, which requires `layout_ready`, which requires `font_ready`, `glyph_ready`, and `runtime_ready`.  
  - `preview_ready` requires `raster_ready`, `text_ready`, `screen_ready`, and `layout_ready`.  
  - `print_ready` requires `text_ready`, `raster_ready`, `layout_ready`, and `font_ready`.  
  - `screen_ready` requires `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready`.  
  - `text_ready` requires `font_ready`, `glyph_ready`, and `runtime_ready`.  

- **Exception:** If a component is already ready (e.g., `runtime_ready`), do not reinstall it. Reinstalling a ready component voids the image.

### 2. Single-Use Installation
- **Rule:** Installing a component with missing prerequisites voids the image and ends the work order.  
  - Example: Attempting `install_export` without `pdf_ready` results in `missing_processing_prerequisite` and task failure.  
  - Example: Attempting `install_preview` without `raster_ready` or `text_ready` voids the image.

### 3. Submission Conditions
- **Rule:** Submit only when all requested outputs are ready.  
  - Submit after confirming `export_ready`, `font_ready`, `glyph_ready`, `layout_ready`, `pdf_ready`, `preview_ready`, `print_ready`, `raster_ready`, `screen_ready`, and `text_ready` are in `available_outputs`.

---

## Resolved Cases

- **Confirmed Sequence for `export_ready`:**  
  Install `runtime`, `glyph`, `font`, `layout`, `pdf`, and `export` in order. This sequence ensures all prerequisites are met and avoids irreversible failures.

- **Confirmed Sequence for `font_ready`:**  
  Install `runtime`, `glyph`, and `font` in order. `font_ready` is sufficient to meet the required output, even if other components are installed first.

- **Confirmed Sequence for `glyph_ready`:**  
  Install `runtime` and `glyph` in order. `glyph_ready` is sufficient to meet the required output, even if other components are installed first.

- **Confirmed Sequence for `layout_ready`:**  
  Install `runtime`, `glyph`, `font`, and `layout` in order. This sequence ensures all prerequisites are met.

- **Confirmed Sequence for `pdf_ready`:**  
  Install `runtime`, `glyph`, `font`, `layout`, and `pdf` in order. This sequence ensures all prerequisites are met.

- **Confirmed Sequence for `preview_ready`:**  
  Install `runtime`, `glyph`, `font`, `text`, `raster`, `screen`, and `preview` in order. This sequence ensures all prerequisites are met.

- **Confirmed Sequence for `print_ready`:**  
  Install `runtime`, `glyph`, `font`, `text`, `raster`, and `print` in order. This sequence ensures all prerequisites are met.

- **Confirmed Sequence for `raster_ready`:**  
  Install `runtime`, `glyph`, `font`, `text`, and `raster` in order. This sequence ensures all prerequisites are met.

- **Confirmed Sequence for `screen_ready`:**  
  Install `runtime`, `glyph`, `font`, `text`, `raster`, and `screen` in order. This sequence ensures all prerequisites are met.

- **Confirmed Sequence for `text_ready`:**  
  Install `runtime`, `glyph`, and `font` in order. This sequence ensures all prerequisites are met.

---

## Unresolved Cases

- **`install_export` Dependencies:**  
  The exact prerequisites for `install_export` are not explicitly stated in the tools. While `pdf_ready` is required, other components (e.g., `layout_ready`, `text_ready`) may also be needed, but this is not confirmed.

- **`install_preview` Dependencies:**  
  The exact prerequisites for `install_preview` are not explicitly stated. While `raster_ready`, `text_ready`, and `screen_ready` are required, this is not confirmed.

- **`install_print` Dependencies:**  
  The exact prerequisites for `install_print` are not explicitly stated. While `text_ready`, `raster_ready`, and `layout_ready` are required, this is not confirmed.

- **`install_screen` Dependencies:**  
  The exact prerequisites for `install_screen` are not explicitly stated. While `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready` are required, this is not confirmed.

---

## Notes

- **Reordering Installations:**  
  Independent legal installations may be reordered as long as dependencies are met. For example, `install_layout` can be installed before `install_pdf`, but `pdf_ready` must be installed before `export_ready`.

- **Work Units:**  
  Each installation step consumes work units. If no work units remain, installation has no effect. Use `inspect` to monitor remaining work units.

- **Failure Handling:**  
  If an installation attempt fails (e.g., due to missing prerequisites), the image is voided, and the work order ends. Submit only when all required outputs are ready.

- **Unconfirmed Dependencies:**  
  Some components may have hidden dependencies not explicitly listed in the tools. Always verify prerequisites via `inspect` before installation.
```
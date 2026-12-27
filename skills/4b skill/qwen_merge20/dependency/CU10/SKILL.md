

```markdown
# Skill: Install Components for Required Output

## Application Procedure
To achieve the required output, follow these steps:
1. **Inspect** the current image to identify missing components and available outputs.
2. **Install components** in the correct order, ensuring all prerequisites are met.
3. **Submit** the work order only when all requested outputs are ready.

---

## Conditional Rules

### 1. **Install in Sequence for `export_ready`**
- **Prerequisites**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, `pdf_ready` must be installed in sequence.
- **Action**: Install `install_export` only after all prerequisites are ready.
- **Failure**: If any prerequisite is missing, the installation of `export_ready` voids the image.

### 2. **Install `pdf_ready`**
- **Prerequisites**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, and `layout_ready` (unconfirmed).
- **Action**: Install `install_pdf` only after all listed prerequisites are ready.
- **Failure**: If `layout_ready` is missing, the installation of `pdf_ready` voids the image (unresolved case).

### 3. **Install `layout_ready`**
- **Prerequisites**: `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` (confirmed).
- **Action**: Install `install_layout` after all prerequisites are ready.
- **Failure**: Missing prerequisites void the image.

### 4. **Install `preview_ready`**
- **Prerequisites**: `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, and `screen_ready` (confirmed).
- **Action**: Install `install_preview` only after all prerequisites are ready.
- **Failure**: Missing prerequisites void the image.

### 5. **Install `print_ready`**
- **Prerequisites**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, and `layout_ready` (confirmed).
- **Action**: Install `install_print` after all prerequisites are ready.
- **Failure**: Missing prerequisites void the image.

### 6. **Install `screen_ready`**
- **Prerequisites**: `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready` (confirmed).
- **Action**: Install `install_screen` after all prerequisites are ready.
- **Failure**: Missing prerequisites void the image.

### 7. **Install `text_ready`**
- **Prerequisites**: `runtime_ready`, `glyph_ready`, `font_ready` (confirmed).
- **Action**: Install `install_text` after all prerequisites are ready.
- **Failure**: Missing prerequisites void the image.

### 8. **Install `glyph_ready`**
- **Prerequisites**: `runtime_ready` (confirmed).
- **Action**: Install `install_glyph` after `runtime_ready` is ready.
- **Failure**: Missing `runtime_ready` voids the image.

### 9. **Install `font_ready`**
- **Prerequisites**: `runtime_ready`, `glyph_ready` (confirmed).
- **Action**: Install `install_font` after both prerequisites are ready.
- **Failure**: Missing prerequisites void the image.

### 10. **Install `runtime_ready`**
- **Prerequisites**: None (pre-installed).
- **Action**: Install `install_runtime` if not already present.

---

## Unresolved Cases
- **`export_ready`**: Requires an unspecified prerequisite (e.g., `layout_ready`, `pdf_ready`, or another untested component) not explicitly listed in available outputs.
- **`pdf_ready`**: May depend on `layout_ready` or other untested components, but this is not confirmed by the trajectory.
- **`preview_ready`**: May require `layout_ready` or `pdf_ready`, but this is not explicitly confirmed.
- **`print_ready`**: May depend on `layout_ready` or other untested components, but this is not confirmed by the trajectory.

---

## Key Rules
- **Single-Use Installation**: Installing a component with missing prerequisites voids the image.
- **Submit Only When Ready**: Submit the work order when all required outputs are present in `available_outputs`.
- **Install Only Required Components**: Avoid installing non-target components unless explicitly required.
- **Order Matters**: Components must be installed in the correct sequence to avoid voiding the image.

---

## Notes
- **Work Units**: Each installation consumes one work unit. Submit when all outputs are ready, regardless of remaining work units.
- **Failure Handling**: A failed installation (e.g., `install_export` with missing prerequisites) voids the image and ends the order.
- **Reordering**: Independent installations can be reordered, but dependencies must be met for downstream components.
```
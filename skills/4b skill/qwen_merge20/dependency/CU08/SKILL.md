

```markdown
# Skill: CU08 Installation Guidance

## Application Procedure
1. **Inspect** the current image to determine available outputs and remaining resources using the `inspect` tool.
2. **Identify the required_output** specified in the task.
3. **Install components** in the order dictated by dependencies for the required_output. Only install components that are missing or necessary for the required_output.
4. **Submit** the work order using `submit_installation` when all requested outputs are ready.

---

## Conditional Rules

### 1. Required Output: `font_ready`
- **Action**: Install the `font` component.
- **Dependencies**: None. `font_ready` is achieved directly by installing `font`.
- **Submit**: Immediately after installing `font`.

### 2. Required Output: `glyph_ready`
- **Action**: Install the `glyph` component.
- **Dependencies**: None. `glyph_ready` is achieved directly by installing `glyph`.
- **Submit**: Immediately after installing `glyph`.

### 3. Required Output: `text_ready`
- **Action**: Install the `text` component after `runtime`, `glyph`, and `font` are installed.
- **Dependencies**: `runtime_ready`, `glyph_ready`, `font_ready`.
- **Submit**: After `text_ready` is produced.

### 4. Required Output: `export_ready`
- **Action**: Install `export` after installing `font`, `glyph`, `text`, `layout`, `raster`, and `pdf`.
- **Dependencies**: `font_ready`, `glyph_ready`, `text_ready`, `layout_ready`, `raster_ready`, `pdf_ready`.
- **Submit**: After all components are installed and `export_ready` is produced.

### 5. Required Output: `layout_ready`
- **Action**: Install `layout` after `runtime`, `glyph`, `font`, and `text`.
- **Dependencies**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`.
- **Submit**: After `layout_ready` is produced.

### 6. Required Output: `pdf_ready`
- **Action**: Install `pdf` after `layout_ready` is installed.
- **Dependencies**: `layout_ready`.
- **Submit**: After `pdf_ready` is produced.

### 7. Required Output: `screen_ready`
- **Action**: Install `screen` after `runtime`, `glyph`, `font`, and `text`.
- **Dependencies**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`.
- **Submit**: After `screen_ready` is produced.

### 8. Required Output: `preview_ready`
- **Action**: Install `preview` after `runtime`, `glyph`, `font`, `text`, and `screen`.
- **Dependencies**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `screen_ready`.
- **Submit**: After `preview_ready` is produced.

### 9. Required Output: `print_ready`
- **Action**: Install `print` directly.
- **Dependencies**: None. `print_ready` is achieved directly by installing `print`.
- **Submit**: Immediately after installing `print`.

### 10. Required Output: `raster_ready`
- **Action**: Install `raster` after `runtime`, `glyph`, `font`, and `text`.
- **Dependencies**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`.
- **Submit**: After `raster_ready` is produced.

---

## Unresolved Cases

1. **Export Ready Dependencies**: The sequence for `export_ready` (font, glyph, text, layout, raster, pdf) is required, but it is uncertain if all components are strictly necessary or if some can be omitted without voiding the image.
2. **Layout Ready Prerequisites**: While `layout_ready` depends on `runtime`, `glyph`, `font`, and `text`, it is unclear if `layout` itself requires additional components not explicitly mentioned in the trajectory.
3. **Print Ready Dependencies**: The failure to install `print_ready` in some cases may be due to untested prerequisites (e.g., `layout_ready` or `pdf_ready`), which are not confirmed in the evidence.
4. **Raster Ready Dependencies**: The sequence for `raster_ready` (runtime, glyph, font, text) is required, but it is uncertain if `layout_ready` is also a prerequisite for `raster_ready`.
5. **Screen Ready Dependencies**: While `screen_ready` depends on `runtime`, `glyph`, `font`, and `text`, it is unclear if `layout_ready` or `preview_ready` are required for `screen_ready`.

---

## Key Rules
- **Install Only Missing Components**: Only install components that are missing or necessary for the required_output. Installing already-ready components voids the image.
- **Single-Use Installations**: Installing a component that is already ready or with missing prerequisites permanently voids the image.
- **Submit When Ready**: Submit the work order when all requested outputs are ready, regardless of other installed components.
- **Order of Installations**: Independent installations may be reordered, but sequences are required for outputs like `export_ready`, `layout_ready`, and `preview_ready`.

---

## Notes
- **Redundant Installations**: Installing non-required components (e.g., `pdf_ready` after `export_ready`) may fail if prerequisites are unmet, even if the required_output is already achieved.
- **Work Units**: Each installation consumes one work unit. Submission and inspection cost zero.
- **Failure Handling**: If an installation fails due to missing prerequisites, the image is voided, and the task ends. The agent must retry with the missing components.
```
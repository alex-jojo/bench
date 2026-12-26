

```markdown
# Skill: CU06 Installation and Submission

## Application Procedure

1. **Inspect Available Outputs**: Use the `inspect` tool to check the current image's available outputs and remaining resources. Note any pre-installed components and their readiness status.
2. **Determine Required Output**: Identify the target output (e.g., `export_ready`, `font_ready`, `layout_ready`, etc.) from the task's required_output.
3. **Check Readiness**: If the required output is already `ready` in `available_outputs`, proceed to **submit** the installation.
4. **Install Dependencies**: If the required output is not ready, determine its dependencies and install them in the correct order if required. Some components may be installable independently if their prerequisites are already met.
5. **Install Target Component**: After all dependencies are installed, install the target component using the appropriate `install_*` tool.
6. **Submit**: Once all required outputs are ready, use `submit_installation` to finalize the work order.

---

## Conditional Rules

### 1. **Component Readiness Check**
- **If the required output is already ready**:
  - Submit immediately. No further actions are needed.
- **If the required output is not ready**:
  - Proceed to install dependencies as per the following rules.

### 2. **Dependency Installation Order**
- **Export (`export_ready`)**:
  - Must be installed **after** installing `runtime`, `glyph`, `font`, `text`, `layout`, and `pdf` in sequence. This sequence is **required** for `export_ready` to be valid.
  - **Failure to install prerequisites** voids the image and ends the order.
- **Layout (`layout_ready`)**:
  - Requires `runtime`, `glyph`, `font`, and `text` to be installed first. Installing `layout` before these components voids the image.
- **Print (`print_ready`)**:
  - Requires `layout_ready` to be installed first. Installing `print` without `layout` voids the image.
- **PDF (`pdf_ready`)**:
  - Requires `runtime`, `glyph`, `font`, `text`, and `layout` to be installed. Missing any of these voids the image.
- **Raster (`raster_ready`)**:
  - Requires `runtime`, `glyph`, `font`, `text`, and `layout` to be installed. Missing any of these voids the image.
- **Screen (`screen_ready`)**:
  - Can be installed independently if `runtime`, `glyph`, and `font` are already ready. No prior installation of `screen` is required.
- **Glyph (`glyph_ready`)**:
  - Can be installed directly even if `runtime` is not installed. No prior installation of `glyph` is required.
- **Font (`font_ready`)**:
  - Can be installed directly if `runtime` and `glyph` are already ready. No prior installation of `font` is required.
- **Text (`text_ready`)**:
  - Can be installed directly if `runtime`, `glyph`, and `font` are already ready. No prior installation of `text` is required.

### 3. **Independent Installation**
- **Components like `glyph_ready`, `font_ready`, `text_ready`, and `screen_ready`** can be installed independently if their prerequisites are met. For example:
  - Install `glyph_ready` directly if `runtime` is already ready.
  - Install `font_ready` directly if `runtime` and `glyph` are already ready.
  - Install `text_ready` directly if `runtime`, `glyph`, and `font` are already ready.
  - Install `screen_ready` directly if `runtime`, `glyph`, and `font` are already ready.

### 4. **Single-Use Installation**
- **Installing a component that is already ready** or **with missing prerequisites** voids the image and ends the order.
- **Reusing available outputs** is allowed, but installing a component that is already ready is not permitted.

### 5. **Submission Requirements**
- **Submit** only when **all requested outputs** are ready.
- **Do not submit** if any required output is missing or unready.

---

## Unresolved Cases

- **Export Component**: Could the `export_ready` component be installed independently without prior installations? The trajectory does not test this scenario, but the rules explicitly state that all prior components are required for `export_ready` to be valid.
- **PDF and Raster Dependencies**: The exact prerequisites for `pdf_ready` and `raster_ready` are not fully specified. It is unclear whether `layout_ready` or `export_ready` are required for these components.
- **Print Component**: The trajectory shows that `print_ready` requires `layout_ready` to be installed first. However, the system does not explicitly confirm this dependency in the rules.
- **Screen Component**: The trajectory shows that `screen_ready` can be installed independently, but it is unclear if other components (e.g., `layout_ready`) are required for `screen_ready`.

---

## Supported Rules

- **Install only missing components** needed for the required output.
- **Installation is single-use**: Installing a component that is already ready or with missing prerequisites voids the image.
- **Reuse supplied outputs**: Install components in the order required by dependencies, but avoid redundant installations.
- **Submit when all outputs are ready**: Finalize the work order only after all required outputs are confirmed as ready.

---

## Notes

- **Component Dependencies**: Some components (e.g., `export_ready`, `layout_ready`, `print_ready`, `pdf_ready`, `raster_ready`) require a specific sequence of prior installations. Others (e.g., `glyph_ready`, `font_ready`, `text_ready`, `screen_ready`) can be installed independently if their prerequisites are met.
- **Failure Handling**: If an installation fails due to missing prerequisites, the image is voided, and the work order ends. Ensure all prerequisites are met before installing any component.
- **Work Unit Constraints**: The number of work units available may limit the number of installations, but the rules prioritize completing the task with the fewest calls.
```
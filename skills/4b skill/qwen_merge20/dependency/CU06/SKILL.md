

```markdown
# Skill: Component Installation for Required Outputs

## Application Procedure

1. **Inspect Available Outputs**: Use the `inspect` tool to check the current state of `available_outputs` and `remaining_resources`. Identify which components are already installed and which are missing.

2. **Install Components in Required Order**: Follow the dependency chain for the target output. Install components sequentially as specified in the trajectory, ensuring each prerequisite is installed before the next. Reuse already-installed components where possible.

3. **Submit When Ready**: Once all required outputs are confirmed as ready in `available_outputs`, use `submit_installation` to finalize the work order.

---

## Conditional Rules

### 1. Dependency Chains
- **`export_ready`** requires:  
  - `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready`.  
  - **Failure**: Installing `export_ready` without all prerequisites voids the image.

- **`font_ready`** requires:  
  - `runtime_ready` → `glyph_ready` → `font_ready`.  
  - **Failure**: Installing `font_ready` without `runtime_ready` or `glyph_ready` voids the image.

- **`layout_ready`** requires:  
  - `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready`.  
  - **Failure**: Installing `layout_ready` without prior components voids the image.

- **`pdf_ready`** requires:  
  - `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready`.  
  - **Failure**: Missing any prerequisite (e.g., `layout_ready`) voids the image.

- **`preview_ready`** requires:  
  - `runtime_ready` → `glyph_ready` → `font_ready` → `screen_ready` → `preview_ready`.  
  - **Failure**: Missing `screen_ready` or other unlisted prerequisites voids the image.

- **`print_ready`** requires:  
  - `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `print_ready`.  
  - **Failure**: Missing `layout_ready` voids the image.

- **`raster_ready`** requires:  
  - `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `raster_ready`.  
  - **Failure**: Missing any prerequisite voids the image.

- **`screen_ready`** requires:  
  - `runtime_ready` → `glyph_ready` → `font_ready` → `screen_ready`.  
  - **Failure**: Missing `runtime_ready`, `glyph_ready`, or `font_ready` voids the image.

- **`text_ready`** requires:  
  - `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready`.  
  - **Failure**: Missing any prerequisite voids the image.

### 2. Single-Use Installation
- **Rule**: Installing a component already ready or with missing prerequisites voids the image.  
- **Exception**: Pre-installed components (e.g., `runtime_ready`) are not subject to this rule.

### 3. Submission Conditions
- **Rule**: Submit only when all requested outputs are confirmed in `available_outputs`.  
- **Exception**: Failed installations (e.g., `install_export` without prerequisites) do not affect submission for other outputs.

### 4. Order of Installations
- **Rule**: Independent legal installations can be reordered, but the trajectory explicitly validates the sequence for required outputs (e.g., `runtime`, `glyph`, `font`, `text`, `layout`, `pdf` for `export_ready`).  
- **Exception**: Reordering may fail if dependencies are not explicitly met (e.g., `preview_ready` requires `screen_ready`).

---

## Unresolved Cases

1. **Dependency Chain for `export_ready`**: The exact prerequisite for `export_ready` is not explicitly defined in the rules, but the trajectory confirms the sequence of components.  
2. **`preview_ready` Prerequisites**: The system may require an unlisted component (e.g., `layout_ready`) not explicitly tracked in `available_outputs`.  
3. **`print_ready` Dependencies**: The trajectory shows `layout_ready` is required, but this is not explicitly stated in the rules.  
4. **`raster_ready` and `pdf_ready`**: The exact dependency on `layout_ready` is inferred from the trajectory but not explicitly defined in the common instructions.

---

## Supported Cases

- **`font_ready`**: Installed after `runtime_ready` and `glyph_ready` (R03).  
- **`text_ready`**: Installed after `runtime_ready`, `glyph_ready`, and `font_ready` (R09).  
- **`layout_ready`**: Installed after `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` (R07).  
- **`export_ready`**: Achieved by installing `runtime`, `glyph`, `font`, `text`, `layout`, and `pdf` in sequence (R01).  
- **`screen_ready`**: Installed after `runtime`, `glyph`, and `font` (R17).

---

## Notes

- **Work Unit Management**: Each installation consumes a work unit. Install only missing components to avoid resource exhaustion.  
- **Failed Installations**: A failed `install_export` or `install_pdf` indicates a missing prerequisite, but this does not invalidate other required outputs.  
- **Unverified Dependencies**: Some components (e.g., `preview_ready`) may depend on unlisted prerequisites, requiring further testing.

This skill synthesizes the observed dependency chains, single-use rules, and submission conditions from the trajectory, ensuring compliance with the common instructions while addressing unresolved cases.
```
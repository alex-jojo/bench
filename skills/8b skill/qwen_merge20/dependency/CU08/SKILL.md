

# CU08 Skill: Component Installation and Dependency Management

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to identify `available_outputs` and `starting_stock`. Confirm all pre-installed components (e.g., `runtime_ready`) and verify prerequisites for target outputs.
2. **Install Required Components**: Proceed in the order dictated by dependencies for the target output. Use `install_*` tools to add missing components to `available_outputs`.
3. **Validate Dependencies**: Before installing a component, ensure all prerequisites (e.g., `layout_ready` for `print_ready`, `glyph_ready` for `font_ready`) are present via `inspect`.
4. **Submit When Ready**: Only call `submit_installation` when all required outputs (explicitly named in `required_output` and implicitly required by dependencies) are in `available_outputs`.

---

## Conditional Rules

### **Component Installation Order**
- **Export**: Install `glyph`, `font`, `text`, `layout`, `raster`, `pdf`, then `export`. Missing any intermediate step voids the image.
- **Font**: Requires `runtime_ready` and `glyph_ready` before installation. Install `runtime`, then `glyph`, then `font`.
- **Glyph**: Depends on `runtime_ready`. Install `runtime` first.
- **Layout**: Requires `glyph`, `font`, `text` in sequence. Install `glyph`, `font`, `text`, then `layout`.
- **PDF**: Needs `glyph`, `font`, `text`, `layout`, `raster` in order. Install `raster` before `pdf`.
- **Print**: Must have `layout_ready` installed. Install `layout` before `print`.
- **Preview**: Requires unlisted prerequisites (e.g., `layout`, `export`, or `raster`). Verify via `inspect` before installation.
- **Raster**: Depends on `layout_ready`. Install `layout` before `raster`.
- **Screen**: Requires `text_ready` and `font_ready`. Install `font`, `glyph`, `text`, then `screen`.
- **Text**: Needs `font_ready` and `glyph_ready`. Install `glyph`, `font`, then `text`.

### **Submission Requirements**
- Submit only when all outputs in `required_output` and their implicit dependencies (e.g., `layout_ready` for `pdf_ready`) are in `available_outputs`.
- Submitting with missing prerequisites (e.g., `raster_ready` for `pdf_ready`) results in failure.

### **Error Handling**
- **Missing Prerequisites**: If `install_*` fails due to `missing_processing_prerequisite`, backtrack to install missing components (e.g., `layout_ready` for `print_ready`).
- **Voided Image**: Installing a component already in `available_outputs` or missing prerequisites permanently ends the order. Reinstall only if all dependencies are met.

---

## Unresolved Cases
- **Export Prerequisites**: The exact prerequisites for `export_ready` may include components like `pdf_ready` or `raster_ready` not explicitly listed in the trajectory.
- **Preview Dependencies**: The unlisted prerequisites for `preview_ready` (e.g., `layout_ready`, `export_ready`) are unconfirmed.
- **Print Variability**: While `layout_ready` is explicitly required for `print_ready`, other components (e.g., `pdf_ready`) might also be needed in different contexts.
- **Resource Constraints**: Work unit exhaustion during installation could cause failures, but this is not tested in the observed cases.

---

## Notes
- **Dependency Chains**: The observed sequences (e.g., `runtime → glyph → font → text → layout → raster → pdf → export`) are validated for success but may not apply universally.
- **Independent Installations**: Components like `screen_ready` or `preview_ready` can be installed in parallel if their prerequisites are met.
- **Submission Scope**: Ensure all outputs in `required_output` and their dependencies are ready before final submission.
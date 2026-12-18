

```markdown
# Skill: Component Installation and Submission for Export Readiness

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to confirm `starting_stock` and available work units. Verify all components in `available_outputs` and remaining resources.
2. **Install Prerequisites Sequentially**: 
   - Install `runtime_ready` first (if not already present).
   - Install `glyph_ready` next (if not already present).
   - Install `font_ready` after `glyph_ready` and `runtime_ready`.
   - Install `text_ready` after `font_ready`.
   - Install `layout_ready` after `text_ready`.
   - Install `pdf_ready` after `layout_ready`.
   - Install `export_ready` last, ensuring `layout_ready` is installed.
3. **Check Dependencies Before Installation**: 
   - For `install_export`, confirm `layout_ready` is available.
   - For `install_font`, confirm `runtime_ready` and `glyph_ready` are available.
   - For `install_pdf`, confirm `layout_ready` is available.
   - For `install_print`, confirm `raster_ready` is available.
   - For `install_preview`, confirm `layout_ready`, `text_ready`, and `screen_ready` are available.
   - For `install_raster`, confirm `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` are available.
   - For `install_screen`, confirm `runtime_ready` and `glyph_ready` are available.
   - For `install_text`, confirm `font_ready`, `glyph_ready`, and `runtime_ready` are available.
4. **Submit When Ready**: Once all required outputs (e.g., `export_ready`) are in `available_outputs`, use `submit_installation`.

## Conditional Rules
- **Prerequisite Enforcement**: 
  - `install_export` requires `layout_ready` (confirmed by failure in R02/R08). 
  - `install_font` requires `runtime_ready` and `glyph_ready` (confirmed by R03/R04). 
  - `install_pdf` requires `layout_ready` (confirmed by R10/R09). 
  - `install_print` requires `raster_ready` (confirmed by R14). 
  - `install_preview` requires `layout_ready`, `text_ready`, and `screen_ready` (confirmed by R11/R12). 
  - `install_raster` requires `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` (confirmed by R16). 
  - `install_screen` requires `runtime_ready` and `glyph_ready` (confirmed by R18). 
  - `install_text` requires `font_ready`, `glyph_ready`, and `runtime_ready` (confirmed by R19). 
- **Work Unit Management**: 
  - Each installation consumes one work unit. Ensure sufficient units before critical steps (e.g., `install_export`). 
  - If work units are exhausted, no installation can proceed. 
- **Single-Use Constraint**: 
  - Installing a component already present in `available_outputs` or with missing prerequisites voids the image and ends the order. 
  - Reinstalling a component after it is ready is invalid. 
- **Submission Condition**: 
  - Submit only when all required outputs (e.g., `export_ready`) are explicitly produced. 
  - Premature submission (before `export_ready`) results in failure. 

## Unresolved Cases
- **Dependency Ambiguity**: 
  - `install_export` may require additional prerequisites beyond `layout_ready` (e.g., `pdf_ready` or `text_ready`), but this is untested. 
  - `install_pdf` may require `text_ready` or `raster_ready` in addition to `layout_ready`, but this is unconfirmed. 
  - `install_print` may depend on `layout_ready` or `preview_ready`, but the exact dependency is unresolved. 
  - `install_raster` may require `preview_ready` or `export_ready`, though this is not explicitly stated. 
- **Redundancy Risk**: 
  - Components like `pdf_ready`, `preview_ready`, or `print_ready` may be optional for `export_ready`, but their inclusion in the trajectory suggests they could be artifacts of the starting state. 
  - `raster_ready` may not be strictly required for `print_ready` in all contexts, though the observed failure in R14 implies it is critical in this case. 
- **Alternative Orders**: 
  - Independent installations (e.g., `install_screen` before `install_text`) may be valid if dependencies are met, but the observed sequence prioritizes foundational components first. 
  - The exact order for `install_text`, `install_font`, and `install_glyph` may vary if dependencies are not strictly enforced. 

## Evidence Rules Out
- Installing `export_ready` without `layout_ready` voids the image (R02/R08). 
- Submitting before `export_ready` is invalid (R01). 
- Installing `font_ready` without `runtime_ready` or `glyph_ready` voids the image (R03/R04). 
- Installing `pdf_ready` without `layout_ready` results in a `missing_processing_prerequisite` error (R10/R09). 
- Installing `print_ready` without `raster_ready` voids the image (R14). 
- Installing `preview_ready` without `layout_ready`, `text_ready`, or `screen_ready` fails (R11/R12). 
- Installing `raster_ready` without `glyph_ready`, `font_ready`, `text_ready`, or `layout_ready` voids the image (R16). 
- Installing `screen_ready` without `runtime_ready` or `glyph_ready` fails (R18). 
- Installing `text_ready` without `font_ready`, `glyph_ready`, or `runtime_ready` voids the image (R19). 

## Key Takeaways
- The trajectory prioritizes foundational components (`runtime`, `glyph`, `font`) before higher-level ones (`layout`, `pdf`, `export`). 
- Prerequisites must be explicitly verified before installation to avoid voiding the image. 
- Submit only after all required outputs are explicitly produced. 
- Work unit constraints and unlisted dependencies may affect success, but the observed sequence provides a validated path. 
```
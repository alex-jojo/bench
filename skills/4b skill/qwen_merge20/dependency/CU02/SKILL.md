

```markdown
# CU02 Skill: Component Installation and Submission

## Application Procedure

1. **Inspect Available Outputs**  
   Use `inspect` to confirm current `available_outputs` and remaining resources. Note any pre-installed components (e.g., `runtime_ready`).

2. **Determine Required Output**  
   Identify the target output from `required_output` (e.g., `export_ready`, `font_ready`, `preview_ready`, etc.). This is the only output that must be explicitly installed.

3. **Install Components in Valid Order**  
   Follow the validated sequence:  
   - `install_runtime`  
   - `install_glyph`  
   - `install_font`  
   - `install_text`  
   - `install_layout`  
   - `install_pdf`  
   - `install_export`  
   (This sequence ensures all prerequisites for `export_ready` are met, as per observed trajectories.)

4. **Check Prerequisites for Each Component**  
   Before installing a component, ensure all required prerequisites are present in `available_outputs`. If a component is already ready or missing prerequisites, installation voids the image.

5. **Submit When Required Output is Ready**  
   Use `submit_installation` only when the target output (e.g., `export_ready`) is confirmed in `available_outputs`. Submitting ends the work order.

---

## Conditional Rules

- **Install Only Required Components**  
  Install only the components needed to achieve the required output. Installing non-required components (e.g., `install_preview`, `install_screen`) may void the image if they lack prerequisites.

- **Prerequisite Check for `install_export`**  
  `install_export` requires `glyph_ready`, `raster_ready`, and possibly `layout_ready` (unconfirmed). Install it only after all dependencies are met.

- **Single-Use Installation**  
  Installing a component that is already ready or with missing prerequisites voids the image and ends the order. For example, `install_export` failed in CU02-R02 due to unmet prerequisites.

- **Submission Triggers**  
  Submit only when the required output is ready. For example, `font_ready` is achieved by installing `install_font` after `runtime_ready` and `glyph_ready`.

- **Unordered Installations**  
  Independent installations (e.g., `install_raster`, `install_font`) may be reordered, but the observed sequence is validated in this case.

---

## Unresolved Cases

- **Prerequisites for `install_export`**  
  The exact dependencies for `install_export` (e.g., `layout_ready`, `pdf_ready`) are not fully identified. The trajectory confirms `glyph_ready` and `raster_ready` are required, but other components may also be needed.

- **Prerequisites for `install_screen`**  
  The required components for `install_screen` (e.g., `layout_ready`) are not explicitly stated. The failure in CU02-R18 suggests a missing prerequisite, but its identity remains unconfirmed.

- **Prerequisites for `install_preview`**  
  The failure in CU02-R06 and CU02-R07 indicates a missing prerequisite for `install_preview`, but the specific component (e.g., `print_ready`, `layout_ready`) is not identified.

- **Prerequisites for `install_pdf`**  
  The failure in CU02-R10 suggests `install_pdf` requires `layout_ready` or `font_ready`, but this is not explicitly confirmed in the tools.

- **Prerequisites for `install_screen`**  
  The failure in CU02-R18 indicates a missing prerequisite for `install_screen`, but the exact component is not specified.

---

## Key Notes

- **Avoid Installing Non-Required Components**  
  Installing components unrelated to the required output (e.g., `install_preview`, `install_screen`) may void the image if they lack prerequisites, even if the target output is already ready.

- **Validation of Sequences**  
  The observed sequence for `export_ready` (install_runtime → install_glyph → install_font → install_text → install_layout → install_pdf → install_export) is validated. Other sequences may work if untested, but the trajectory confirms this order.

- **Submission is Final**  
  Submitting ends the work order. If the required output is not ready, the order remains active until all prerequisites are met.

- **Work Units and Costs**  
  Each installation attempt costs one work unit if available. Submission and inspection cost zero. Failed installations (e.g., `install_export` in CU02-R02) void the image and end the order.
```
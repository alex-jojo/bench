

```markdown
# Skill: CU04 Installation and Submission

## Application Procedure

1. **Inspect Available Outputs**  
   Use the `inspect` tool to verify current `available_outputs` and `remaining_resources`. This step confirms which components are already installed and which are missing.

2. **Install Components in Required Order**  
   Install components sequentially to achieve the **required_output** (`export_ready`), following the validated dependency chain:  
   - `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf` → `install_export`.  
   Each installation step must be confirmed as successful (`processing_completed`). Skipping any component voids the image.

3. **Check for Prerequisites**  
   Before installing any component, ensure all prerequisites are installed. For example:  
   - `install_export` requires `layout_ready` and `pdf_ready`.  
   - `install_font` requires `runtime_ready` and `glyph_ready`.  
   - `install_text` requires `font_ready` and `glyph_ready`.  
   Missing prerequisites trigger a `missing_processing_prerequisite` error, voiding the image.

4. **Submit When Ready**  
   Submit the work order using `submit_installation` only when **all required outputs** are ready. Submitting prematurely or after invalid installations (e.g., missing prerequisites) is invalid.

5. **Handle Unnecessary Installations**  
   Avoid installing components not required for the target output (e.g., `install_raster`, `install_preview`, `install_print`). Such installations void the image if prerequisites are missing or if the component is already ready.

---

## Conditional Rules

- **Single-Use Installations**:  
  Installing a component that is already ready or missing prerequisites permanently voids the image and ends the order. This applies to all tools, including `install_export`, `install_font`, and `install_pdf`.

- **Dependency Chain**:  
  The `export_ready` output is only achievable after all preceding components (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`) are installed. Skipping any step invalidates the sequence.

- **Submission Criteria**:  
  Submit only when **all requested outputs** (e.g., `export_ready`, `font_ready`, `glyph_ready`) are confirmed as `available_outputs`. Submitting after partial installations is invalid.

- **Alternative Sequences**:  
  While the validated sequence is `runtime → glyph → font → text → layout → pdf → export`, alternative orders (e.g., `glyph → runtime → font`) are untested and may fail if dependencies are not met.

- **Unresolved Dependencies**:  
  Some components (e.g., `install_print`, `install_raster`) may depend on unlisted prerequisites (e.g., `layout_config_ready`, `preview_settings_ready`). These are not explicitly confirmed in the trajectory.

---

## Resolved Cases

- **`export_ready`**:  
  Achieved only after installing `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, and `install_export` in sequence. Skipping any step voids the image.

- **`font_ready`**:  
  Achieved by installing `install_runtime` and `install_glyph` first, followed by `install_font`. No prerequisites are explicitly required beyond these steps.

- **`glyph_ready`**:  
  Achieved directly via `install_glyph`. Other components (`install_runtime`, `install_font`) are not required for this output.

- **`text_ready`**:  
  Achieved by installing `install_runtime`, `install_glyph`, and `install_font` in order. No prerequisites are explicitly required beyond these steps.

- **`layout_ready`**:  
  Achieved by installing `install_runtime`, `install_glyph`, `install_font`, `install_text`, and `install_layout` in sequence. No prerequisites are explicitly required beyond these steps.

---

## Unresolved Cases

- **`install_print` and `install_raster`**:  
  These components may depend on unlisted prerequisites (e.g., `layout_config_ready`, `preview_settings_ready`). Their installation fails due to missing dependencies, but the exact cause is unconfirmed.

- **`install_pdf`**:  
  Requires `layout_ready` and `text_ready` (unconfirmed), but the trajectory shows these are installed. Alternative dependencies (e.g., `font_ready`) are not explicitly tested.

- **`install_preview`**:  
  Achieved directly via `install_preview`, but its dependencies (e.g., `layout_ready`, `pdf_ready`) are not explicitly required. This may vary across work orders.

- **Alternative Installation Orders**:  
  The validated sequence for `export_ready` is `runtime → glyph → font → text → layout → pdf → export`, but alternative orders (e.g., `layout → text → pdf`) are untested and may fail if dependencies are not met.

---

## Notes

- **Work Units**:  
  Each installation consumes one work unit. Installations with missing prerequisites void the image, but work units are not explicitly tracked in the trajectory.

- **Submission Timing**:  
  Submit only when all required outputs are ready. Submitting after invalid installations (e.g., missing prerequisites) is invalid.

- **Single-Use Constraint**:  
  Installing a component already ready or with missing prerequisites voids the image and ends the order. This applies to all tools, including `install_export`, `install_font`, and `install_pdf`.

- **Unlisted Dependencies**:  
  Some components (e.g., `install_print`, `install_raster`) may depend on unlisted prerequisites. These are not explicitly confirmed in the trajectory.
```


# CU07: Component Installation and Dependency Management Skill

## Application Procedure

1. **Inspect Current State**  
   Use `inspect` to verify `available_outputs` and confirm which components are already present (e.g., `runtime_ready` from `starting_stock`).

2. **Identify Target Output**  
   Determine the required output (e.g., `export_ready`, `pdf_ready`, `text_ready`) and map its known dependencies based on confirmed rules.

3. **Install Missing Prerequisites**  
   Install components in a validated sequence, reusing existing outputs. For example:  
   - To achieve `export_ready`:  
     `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `raster_ready` → `pdf_ready` → `export_ready`  
   - To achieve `text_ready`:  
     `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready`  

4. **Avoid Redundant Installations**  
   Skip components already present in `available_outputs` (e.g., do not re-install `runtime_ready`).

5. **Submit When Ready**  
   Use `submit_installation` only when all required outputs are confirmed in `available_outputs`. Submitting prematurely may trigger irreversible failures.

---

## Conditional Rules

### Confirmed Dependencies
- **Export (`export_ready`)**  
  Requires `layout_ready` (confirmed via `missing_processing_prerequisite` error).  
  Depends on: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, `pdf_ready` (sequence validated in trajectory).

- **Font (`font_ready`)**  
  Requires `glyph_ready` and `runtime_ready` (sequence: `runtime` → `glyph` → `font`).

- **Glyph (`glyph_ready`)**  
  Requires `runtime_ready` (observed in trajectory, though unconfirmed as universal rule).

- **Layout (`layout_ready`)**  
  Requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready` (sequence validated).

- **PDF (`pdf_ready`)**  
  Requires `layout_ready` and `raster_ready` (failed attempt without `raster_ready` voided image).

- **Raster (`raster_ready`)**  
  Requires `layout_ready` (observed in trajectory, but prerequisites not explicitly defined).

- **Text (`text_ready`)**  
  Requires `glyph_ready` and `font_ready` (sequence: `glyph` → `font` → `text`).

- **Screen (`screen_ready`)**  
  Requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready` (sequence validated).

---

## Unresolved Cases

1. **Dependency Graph Ambiguity**  
   - The exact dependencies for `export_ready` and `pdf_ready` are not fully defined. For example, `export` may require `pdf` and `raster`, but this is untested.  
   - Intermediate components like `glyph_ready` and `font_ready` may be side effects rather than strict prerequisites for some outputs (e.g., `export_ready`).

2. **Alternative Sequences**  
   - Reordering components (e.g., `font` before `glyph`) may succeed in some cases (e.g., `text_ready` could be installed with `font` before `glyph`).  
   - Skipping components (e.g., omitting `text_ready` for `export_ready`) is untested and may void the image.

3. **Unlisted Prerequisites**  
   - `preview_ready` and `print_ready` failed due to unlisted prerequisites (e.g., `layout_ready`, `raster_ready`, or `export_ready`).  
   - `screen_ready` and `raster_ready` may depend on additional components not explicitly tested.

4. **Runtime as Universal Prerequisite**  
   - While `runtime_ready` is confirmed as foundational, it is unclear if it is required for all components (e.g., `preview`, `print`) or only specific ones.

---

## Action Guidance

- **Reuse Existing Outputs**: Always check `available_outputs` before installing (e.g., use `runtime_ready` from `starting_stock`).  
- **Validate Dependencies**: Use `inspect` to confirm prerequisites for components like `preview` or `print` before installing.  
- **Submit Immediately**: Once the required output is confirmed (e.g., `text_ready`), submit to avoid unnecessary installations.  
- **Avoid Redundancy**: Reinstalling a component already present will void the image.  

**Example Trajectory for `export_ready`**:
1. Confirm `runtime_ready` is present.  
2. Install `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `raster_ready` → `pdf_ready` → `export_ready`.  
3. Submit when `export_ready` is in `available_outputs`.  

**Example Trajectory for `text_ready`**:
1. Confirm `runtime_ready` is present.  
2. Install `glyph_ready` → `font_ready` → `text_ready`.  
3. Submit immediately.  

**Uncertainty**: If a component like `print_ready` is required, inspect for unlisted prerequisites (e.g., `raster_ready`, `layout_ready`) before installing.
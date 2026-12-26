

# Component Installation Sequence Skill for CU11

## Application Procedure
1. **Inspect** `available_outputs` and `episode_completed_operations` to identify existing components and verify prerequisites.
2. **Install required components in sequence** based on known dependencies (see Conditional Rules below).
3. **Reuse existing outputs** (e.g., `runtime_ready`, `glyph_ready`) to avoid redundant installations.
4. **Submit** using `submit_installation` only when all required outputs are confirmed in `available_outputs`.

---

## Conditional Rules

### Core Dependencies (Confirmed by Trajectory)
- **`export_ready`** requires:
  - `layout_ready` (must be installed before `export`)
  - `runtime_ready`, `glyph_ready`, `font_ready` (indirect dependencies via `layout`)

- **`font_ready`** requires:
  - `runtime_ready`
  - `glyph_ready` (must be installed before `font`)

- **`glyph_ready`** requires:
  - `runtime_ready` (must be installed before `glyph`)

- **`layout_ready`** requires:
  - `runtime_ready`
  - `glyph_ready`
  - `font_ready`
  - `text_ready` (inferred from some trajectories)

- **`pdf_ready`** requires:
  - `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`
  - `raster_ready` (in some cases, untested)

- **`preview_ready`** requires:
  - `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, `screen_ready` (sequence inferred)
  - May require additional untested components (e.g., `export_ready`, `print_ready`)

- **`print_ready`** requires:
  - `runtime_ready` (confirmed)
  - Untested dependencies (e.g., `export_ready`, `raster_ready`, `layout_ready`)

- **`raster_ready`** requires:
  - `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready` (sequence inferred)

- **`screen_ready`** requires:
  - `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready` (sequence inferred)
  - May require untested components (e.g., `export_ready`, `text_ready`)

- **`text_ready`** requires:
  - `runtime_ready`, `glyph_ready`, `font_ready` (must be installed in sequence)

---

## Unresolved Cases
1. **Dependency Variability**: 
   - Some components (e.g., `pdf_ready`, `preview_ready`) may require untested prerequisites (e.g., `raster_ready`, `export_ready`). 
   - No universal dependency graph is confirmed; sequences are inferred from single trajectories.

2. **Installation Order Flexibility**: 
   - While some dependencies are strict (e.g., `font` → `layout`), others (e.g., `glyph` and `font`) may allow reordering if independent. 
   - Unconfirmed whether parallel installation of prerequisites is allowed (e.g., `runtime` + `font`).

3. **Redundant Installations**: 
   - Installing a component already present in `available_outputs` voids the image. 
   - No evidence confirms if reordering independent components (e.g., `font` before `glyph`) would succeed.

4. **Component-Specific Failures**: 
   - `install_print` and `install_screen` failed due to unmet prerequisites not explicitly listed in tool descriptions (e.g., `raster_ready`, `export_ready`). 
   - No universal rule exists for these cases; further testing required.

---

## Key Constraints
- **Single-use installations**: Each component can only be installed once. Reinstalling a ready component voids the image.
- **Work unit limits**: Installations cost 1 work unit (if available). Submitting costs 0.
- **Submission timing**: Only submit when all required outputs are in `available_outputs` and no further actions are needed.

---

## Example Workflow (for `export_ready`)
1. **Inspect** to confirm `runtime_ready` is present.
2. **Install** `glyph_ready` (requires `runtime_ready`).
3. **Install** `font_ready` (requires `glyph_ready` and `runtime_ready`).
4. **Install** `layout_ready` (requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`).
5. **Install** `export_ready` (requires `layout_ready`).
6. **Submit** when `export_ready` is confirmed.
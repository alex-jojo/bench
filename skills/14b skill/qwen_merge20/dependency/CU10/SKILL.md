

# Skill: Component Installation Sequence and Dependency Resolution for CU10

## Application Procedure

1. **Inspect** the current state using `inspect` to confirm available outputs (`available_outputs`), starting stock, and remaining work units.
2. **Identify the required output** (e.g., `export_ready`, `layout_ready`, etc.) from the work order.
3. **Determine prerequisites** for the target output based on known dependencies (see Conditional Rules below).
4. **Install prerequisites in sequence**:
   - Use `install_*` tools for each required component.
   - Reuse existing outputs (e.g., `runtime_ready` from `starting_stock`) to avoid redundant installations.
   - Confirm each component is installed successfully before proceeding.
5. **Install the target component** once all prerequisites are met.
6. **Submit** using `submit_installation` when the required output is confirmed in `available_outputs`.

---

## Conditional Rules

### Core Dependencies (Confirmed by Trajectory Evidence)
- **`export_ready`** requires:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `raster_ready` → `pdf_ready` (in sequence).
- **`font_ready`** requires:  
  `runtime_ready` (from `starting_stock`) → `glyph_ready`.
- **`glyph_ready`** requires:  
  `runtime_ready` (from `starting_stock`).
- **`layout_ready`** requires:  
  `runtime_ready` → `glyph_ready` → `font_ready`.
- **`raster_ready`** requires:  
  `runtime_ready` (some evidence suggests additional dependencies like `glyph_ready`, `font_ready`, or `text_ready` are untested).
- **`screen_ready`** requires:  
  `layout_ready`.
- **`preview_ready`** requires:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `screen_ready`.
- **`print_ready`** requires:  
  `raster_ready`.
- **`pdf_ready`** requires:  
  `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `raster_ready`.
- **`text_ready`** requires:  
  `runtime_ready` (some evidence suggests additional dependencies like `glyph_ready` or `font_ready` are untested).

### Key Constraints
- **No Reinstallation**: Installing a component already present in `available_outputs` **voids the image** and ends the order.
- **Work Units**: Each installation consumes one work unit (if available). Submitting costs zero work units.
- **Submission Timing**: Submit **only when all required outputs are confirmed** in `available_outputs`.

---

## Unresolved Cases

### Ambiguous Dependencies
1. **`raster_ready`**:  
   - **Conflict**: Some trajectories suggest `raster_ready` requires `glyph_ready`, `font_ready`, and `text_ready`, while others imply it only needs `runtime_ready`.  
   - **Action**: Test minimal paths (e.g., install `raster_ready` after `runtime_ready` only) to resolve.

2. **`text_ready`**:  
   - **Conflict**: Trajectories show `text_ready` succeeds after `glyph_ready` and `font_ready`, but no evidence confirms these are prerequisites.  
   - **Action**: Test installing `text_ready` directly after `runtime_ready` to determine if `glyph_ready`/`font_ready` are optional.

3. **`pdf_ready`**:  
   - **Conflict**: Trajectories indicate `pdf_ready` requires `text_ready` and `raster_ready`, but no evidence confirms these are strictly necessary.  
   - **Action**: Test minimal subsets (e.g., skip `text_ready`) to validate dependencies.

4. **`preview_ready`**:  
   - **Conflict**: Trajectory shows `preview_ready` fails without `layout_ready` and `screen_ready`, but no evidence confirms if `glyph_ready`/`font_ready` are also required.  
   - **Action**: Test installing `preview_ready` after `layout_ready` and `screen_ready` only.

5. **`print_ready`**:  
   - **Conflict**: Trajectory shows `print_ready` fails without `raster_ready`, but no evidence confirms if other components (e.g., `layout_ready`) are also required.  
   - **Action**: Test installing `print_ready` after `raster_ready` only.

---

## Preserved Alternatives

- **Reordering Independent Legal Installations**:  
  If dependencies are not strictly enforced, components like `font_ready` and `glyph_ready` may be reordered (e.g., `font_ready` before `glyph_ready`) if valid.
- **Minimal Installation Paths**:  
  Avoid installing components not explicitly required for the target output (e.g., skip `glyph_ready` if not needed for `text_ready`).
- **Reuse of Outputs**:  
  Always confirm outputs are already present via `inspect` before reinstalling to avoid voiding the image.

---

## Example: Installing `export_ready`

1. **Inspect**: Confirm `runtime_ready` is in `starting_stock`.
2. **Install**:  
   - `install_glyph` → `glyph_ready`  
   - `install_font` → `font_ready`  
   - `install_text` → `text_ready`  
   - `install_raster` → `raster_ready`  
   - `install_pdf` → `pdf_ready`  
3. **Install**: `install_export` → `export_ready`  
4. **Submit**: `submit_installation` when `export_ready` is confirmed.  

**Note**: If `raster_ready` or `pdf_ready` fail, inspect for missing prerequisites (e.g., `layout_ready`, `text_ready`) and adjust the sequence accordingly.
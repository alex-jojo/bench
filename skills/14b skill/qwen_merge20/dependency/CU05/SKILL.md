

# Skill: Component Installation and Dependency Management for Target Output

## Application Procedure
1. **Inspect** the current state using `inspect` to verify:
   - `available_outputs` (including `starting_stock`)
   - `episode_completed_operations` (to infer prior installations)
   - Remaining work units and calls

2. **Determine required output** from the task (e.g., `export_ready`, `layout_ready`, etc.)

3. **Install components in sequence** following dependency chains:
   - Start with `runtime_ready` (if not already in `starting_stock`)
   - Follow component-specific prerequisites (see Conditional Rules)
   - Reuse already installed outputs (e.g., `runtime_ready` for multiple dependencies)

4. **Submit** using `submit_installation` only when:
   - All required outputs are confirmed in `available_outputs`
   - No further installations are needed
   - Work units are sufficient (at least 0 remaining)

5. **Avoid irreversible failures** by:
   - Never installing a component without its prerequisites
   - Skipping non-essential components (e.g., `preview_ready` if not required)
   - Submitting immediately after achieving the target output

---

## Conditional Rules for Component Installation

| Target Output     | Required Prerequisites (Install Order) | Notes |
|------------------|----------------------------------------|-------|
| `export_ready`   | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` | Confirmed by multiple failures when skipping steps |
| `layout_ready`   | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` | Failed when skipping `text_ready` |
| `pdf_ready`      | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` | Failed when skipping `layout_ready` |
| `preview_ready`  | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` | Failed when skipping `layout_ready` |
| `print_ready`    | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `raster_ready` | Observed sequence, but dependencies unconfirmed |
| `raster_ready`   | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` | Failed when skipping `layout_ready` |
| `screen_ready`   | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `raster_ready` | Failed when skipping `raster_ready` |
| `text_ready`     | `runtime_ready` → `glyph_ready` → `font_ready` | Failed when skipping `glyph_ready` or `font_ready` |
| `font_ready`     | `runtime_ready` → `glyph_ready` | Failed when skipping `glyph_ready` |
| `glyph_ready`    | `runtime_ready` | Failed when skipping `runtime_ready` |

---

## Unresolved Cases and Exceptions

- **Unconfirmed Dependencies**:
  - `pdf_ready` may require `raster_ready` or `export_ready` (untested in this instance)
  - `preview_ready` may depend on `export_ready` or `screen_ready` (untested)
  - `print_ready` might not require `raster_ready` (sequence unconfirmed)
  - `screen_ready` could be installed with fewer components (not tested)

- **Ruled-Out Cases**:
  - Installing `export_ready` without `layout_ready` or `pdf_ready` is invalid (confirmed by irreversible failure)
  - Installing `layout_ready` without `text_ready` is invalid (confirmed by failure)
  - Installing `preview_ready` without `layout_ready` is invalid (confirmed by failure)

- **Alternative Paths**:
  - Reordering components (e.g., `font_ready` before `glyph_ready`) may be valid in some cases (untested)
  - Skipping components like `text_ready` for `pdf_ready` is invalid (confirmed by failure)

---

## Key Constraints

- **Work Unit Management**: 
  - Each installation consumes 1 work unit (if available)
  - Submitting costs 0 work units
  - Avoid redundant installations to conserve work units

- **Irreversible Failures**:
  - Installing a component with missing prerequisites voids the image
  - Installing a component that is already ready voids the image
  - Submit only when all required outputs are confirmed

- **Reuse Policy**:
  - Reuse `runtime_ready` if present in `starting_stock`
  - Avoid reinstalling components already in `available_outputs`

---

## Example Workflow for `export_ready`

1. `inspect` → Confirm `starting_stock` has `runtime_ready` (if not, install it)
2. `install_glyph` → Produces `glyph_ready`
3. `install_font` → Produces `font_ready`
4. `install_text` → Produces `text_ready`
5. `install_layout` → Produces `layout_ready`
6. `install_pdf` → Produces `pdf_ready`
7. `install_export` → Produces `export_ready`
8. `submit_installation` → Ends the order

**Note**: If `runtime_ready` is already in `starting_stock`, skip step 1. If any step fails, the image is voided, and the order ends.
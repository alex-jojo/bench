

# Synthesized Skill: Component Installation Dependency Chain for Target Output

## Application Procedure

1. **Inspect Available Outputs**: Use `inspect` to confirm current `available_outputs` and `starting_stock`. Verify which components are already present and which are missing for the target output.
2. **Install Required Prerequisites**: Follow the verified dependency chain for the target output, installing components in sequence. Reuse existing outputs (e.g., `runtime_ready` from `starting_stock`) to minimize calls.
3. **Submit When Ready**: Use `submit_installation` only when all outputs required for the target output are confirmed in `available_outputs`.

---

## Conditional Rules

### Component Dependency Chains

| Target Output      | Required Prerequisites (Installation Order)                          | Notes |
|--------------------|----------------------------------------------------------------------|-------|
| `export_ready`     | `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `pdf_ready` → `export_ready` | Confirmed by successful trajectory. |
| `font_ready`       | `runtime_ready` → `glyph_ready` → `font_ready`                       | Skipping `glyph` or `runtime` voids the image. |
| `layout_ready`     | `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready`      | No evidence confirms fewer prerequisites. |
| `pdf_ready`        | `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `pdf_ready` | `pdf_ready` failed without `layout_ready` in one trajectory. |
| `preview_ready`    | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `raster_ready` → `screen_ready` → `preview_ready` | `preview` failed without `layout_ready` and `raster_ready`. |
| `print_ready`      | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `raster_ready` → `print_ready` | `print` failed without `raster_ready`. |
| `raster_ready`     | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `raster_ready` | `raster` failed without `layout_ready` in one case. |
| `screen_ready`     | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `raster_ready` → `screen_ready` | `screen` failed without all prior components. |
| `text_ready`       | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready`       | No evidence confirms skipping `glyph` or `font`. |
| `glyph_ready`      | `runtime_ready` → `glyph_ready`                                      | `glyph` failed without `runtime_ready`. |

---

## Unresolved Cases

### Untested Possibilities
- **Alternative Sequences**: Some dependencies may be flexible (e.g., `font` might not strictly require `glyph` in other contexts).
- **Minimal Paths**: Reducing prerequisites (e.g., skipping `layout` for `pdf`) may be valid but untested.
- **Component Independence**: Components like `font` and `glyph` may be independent of each other in some cases.

### Ruled-Out Cases
- **Direct Installation Without Prerequisites**: Installing `export_ready` or `print_ready` without required prior components voids the image (confirmed by failures in trajectories).
- **Reinstalling Already-Ready Components**: Installing a component already present in `starting_stock` or `available_outputs` voids the image.

---

## Action Guidance

- **Reuse Existing Outputs**: Always check `starting_stock` and `available_outputs` before installing new components.
- **Avoid Speculative Installs**: Do not install components (e.g., `preview`, `print`) unless their prerequisites are explicitly confirmed.
- **Submit Immediately**: Once the target output is ready, use `submit_installation` to end the order and avoid unnecessary calls.

---

## Example Workflow for `export_ready`

1. Confirm `runtime_ready` is in `starting_stock`.
2. Install `glyph_ready` (requires `runtime_ready`).
3. Install `font_ready` (requires `glyph_ready` and `runtime_ready`).
4. Install `layout_ready` (requires `font_ready`, `glyph_ready`, `runtime_ready`).
5. Install `pdf_ready` (requires `layout_ready`, `font_ready`, `glyph_ready`, `runtime_ready`).
6. Install `export_ready` (requires `pdf_ready`, `layout_ready`, `font_ready`, `glyph_ready`, `runtime_ready`).
7. Submit when `export_ready` is confirmed in `available_outputs`.

---

## Notes

- **Work Units**: Each installation consumes 1 work unit. Minimize redundant steps to avoid exhausting resources.
- **Irreversible Actions**: Installing a component with missing prerequisites or re-installing an already-ready component voids the image and ends the order.